from abc import ABC, abstractmethod
from typing import List
import logging
from models import Operator, LogisticsSkill

logger = logging.getLogger(__name__)


class DatabaseInterface(ABC):
    @abstractmethod
    def connect(self):
        pass
    
    @abstractmethod
    def save_operator(self, operator: Operator):
        pass
    
    @abstractmethod
    def close(self):
        pass


class MongoDBDatabase(DatabaseInterface):
    def __init__(self, uri: str, database: str):
        self.uri = uri
        self.database_name = database
        self.client = None
        self.db = None
    
    def connect(self):
        try:
            from pymongo import MongoClient
            self.client = MongoClient(self.uri)
            self.db = self.client[self.database_name]
            self.client.admin.command('ping')
            logger.info(f"Successfully connected to MongoDB: {self.database_name}")
        except Exception as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            raise
    
    def save_operator(self, operator: Operator):
        try:
            collection = self.db['operators']
            doc = operator.to_dict()
            collection.update_one(
                {'name': operator.name},
                {'$set': doc},
                upsert=True
            )
            logger.info(f"Saved operator {operator.name} with {len(operator.skills)} skills to MongoDB")
        except Exception as e:
            logger.error(f"Failed to save operator {operator.name}: {e}")
            raise
    
    def close(self):
        if self.client:
            self.client.close()
            logger.info("MongoDB connection closed")


class MySQLDatabase(DatabaseInterface):
    def __init__(self, host: str, port: int, user: str, password: str, database: str):
        self.host = host
        self.port = port
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
    
    def connect(self):
        try:
            import pymysql
            self.connection = pymysql.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database,
                charset='utf8mb4',
                cursorclass=pymysql.cursors.DictCursor
            )
            self._create_tables()
            logger.info(f"Successfully connected to MySQL: {self.database}")
        except Exception as e:
            logger.error(f"Failed to connect to MySQL: {e}")
            raise
    
    def _create_tables(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS operators (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL UNIQUE,
                    url VARCHAR(512),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    INDEX idx_name (name)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """)
            
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS logistics_skills (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    operator_id INT NOT NULL,
                    skill_name VARCHAR(255) NOT NULL,
                    `condition` TEXT,
                    room VARCHAR(255) NOT NULL,
                    description TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
                    FOREIGN KEY (operator_id) REFERENCES operators(id) ON DELETE CASCADE,
                    INDEX idx_operator_id (operator_id),
                    INDEX idx_room (room)
                ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
            """)
            
            self.connection.commit()
            logger.info("MySQL tables created or verified")
    
    def save_operator(self, operator: Operator):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO operators (name, url) VALUES (%s, %s) "
                    "ON DUPLICATE KEY UPDATE url = %s",
                    (operator.name, operator.url, operator.url)
                )
                
                cursor.execute("SELECT id FROM operators WHERE name = %s", (operator.name,))
                operator_id = cursor.fetchone()['id']
                
                cursor.execute("DELETE FROM logistics_skills WHERE operator_id = %s", (operator_id,))
                
                for skill in operator.skills:
                    cursor.execute(
                        "INSERT INTO logistics_skills (operator_id, skill_name, `condition`, room, description) "
                        "VALUES (%s, %s, %s, %s, %s)",
                        (operator_id, skill.skill_name, skill.condition, skill.room, skill.description)
                    )
                
                self.connection.commit()
                logger.info(f"Saved operator {operator.name} with {len(operator.skills)} skills to MySQL")
        except Exception as e:
            self.connection.rollback()
            logger.error(f"Failed to save operator {operator.name}: {e}")
            raise
    
    def close(self):
        if self.connection:
            self.connection.close()
            logger.info("MySQL connection closed")


def get_database(config) -> DatabaseInterface:
    if config.DB_TYPE.lower() == 'mongodb':
        db = MongoDBDatabase(config.MONGODB_URI, config.MONGODB_DATABASE)
    elif config.DB_TYPE.lower() == 'mysql':
        db = MySQLDatabase(
            config.MYSQL_HOST,
            config.MYSQL_PORT,
            config.MYSQL_USER,
            config.MYSQL_PASSWORD,
            config.MYSQL_DATABASE
        )
    else:
        raise ValueError(f"Unsupported database type: {config.DB_TYPE}")
    
    db.connect()
    return db
