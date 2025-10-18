import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass


class Config:
    DB_TYPE = os.getenv('DB_TYPE', 'mongodb')
    
    MYSQL_HOST = os.getenv('MYSQL_HOST', 'localhost')
    MYSQL_PORT = int(os.getenv('MYSQL_PORT', 3306))
    MYSQL_USER = os.getenv('MYSQL_USER', 'root')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', '')
    MYSQL_DATABASE = os.getenv('MYSQL_DATABASE', 'arknights')
    
    MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
    MONGODB_DATABASE = os.getenv('MONGODB_DATABASE', 'arknights')
    
    REQUEST_DELAY = float(os.getenv('REQUEST_DELAY', 1.0))
    USER_AGENT = os.getenv('USER_AGENT', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')
    
    BASE_URL = os.getenv('BASE_URL', 'https://prts.wiki')
    OPERATORS_LIST_URL = os.getenv(
        'OPERATORS_LIST_URL',
        f"{BASE_URL.rstrip('/')}/w/%E5%B9%B2%E5%91%98%E4%B8%80%E8%A7%88"
    )
    OPERATOR_PAGE_BASE = os.getenv(
        'OPERATOR_PAGE_BASE',
        f"{BASE_URL.rstrip('/')}/w/"
    )
