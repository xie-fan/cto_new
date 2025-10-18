import logging
import sys
import argparse
from config import Config
from database import get_database
from models import Operator, LogisticsSkill
from utils import export_to_json, export_to_csv, print_statistics

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def fetch_all_operators_from_mongodb(db):
    operators = []
    collection = db.db['operators']
    
    for doc in collection.find():
        skills = [
            LogisticsSkill(
                skill_name=skill['skill_name'],
                condition=skill.get('condition'),
                room=skill['room'],
                description=skill['description']
            )
            for skill in doc.get('skills', [])
        ]
        
        operators.append(Operator(
            name=doc['name'],
            url=doc['url'],
            skills=skills
        ))
    
    return operators


def fetch_all_operators_from_mysql(db):
    operators = []
    
    with db.connection.cursor() as cursor:
        cursor.execute("SELECT id, name, url FROM operators ORDER BY name")
        operator_rows = cursor.fetchall()
        
        for op_row in operator_rows:
            cursor.execute(
                "SELECT skill_name, `condition`, room, description "
                "FROM logistics_skills WHERE operator_id = %s",
                (op_row['id'],)
            )
            skill_rows = cursor.fetchall()
            
            skills = [
                LogisticsSkill(
                    skill_name=skill['skill_name'],
                    condition=skill['condition'],
                    room=skill['room'],
                    description=skill['description']
                )
                for skill in skill_rows
            ]
            
            operators.append(Operator(
                name=op_row['name'],
                url=op_row['url'],
                skills=skills
            ))
    
    return operators


def main():
    parser = argparse.ArgumentParser(description='Export Arknights logistics skills data')
    parser.add_argument('--format', choices=['json', 'csv', 'both'], default='json',
                        help='Export format (default: json)')
    parser.add_argument('--output', default='operators_data',
                        help='Output filename without extension (default: operators_data)')
    parser.add_argument('--stats', action='store_true',
                        help='Print statistics')
    
    args = parser.parse_args()
    
    logger.info("=== Export Data Tool ===")
    
    config = Config()
    
    try:
        db = get_database(config)
        
        logger.info("Fetching data from database...")
        
        if config.DB_TYPE.lower() == 'mongodb':
            operators = fetch_all_operators_from_mongodb(db)
        else:
            operators = fetch_all_operators_from_mysql(db)
        
        logger.info(f"Fetched {len(operators)} operators")
        
        if args.stats or args.format == 'both':
            print_statistics(operators)
        
        if args.format in ['json', 'both']:
            output_file = f"{args.output}.json"
            export_to_json(operators, output_file)
        
        if args.format in ['csv', 'both']:
            output_file = f"{args.output}.csv"
            export_to_csv(operators, output_file)
        
        logger.info("Export completed successfully!")
        
    except Exception as e:
        logger.error(f"Export failed: {e}", exc_info=True)
        sys.exit(1)
    
    finally:
        if db:
            db.close()


if __name__ == "__main__":
    main()
