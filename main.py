import logging
import sys
from config import Config
from scraper import PRTSScraper
from database import get_database

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('scraper.log', encoding='utf-8')
    ]
)

logger = logging.getLogger(__name__)


def main():
    logger.info("=== Arknights Logistics Skills Scraper Started ===")
    
    config = Config()
    logger.info(f"Database type: {config.DB_TYPE}")
    
    db = None
    try:
        db = get_database(config)
        
        scraper = PRTSScraper(config)
        
        logger.info("Fetching operators list...")
        operators_list = scraper.get_operators_list()
        
        if not operators_list:
            logger.error("Failed to fetch operators list")
            return
        
        logger.info(f"Processing {len(operators_list)} operators...")
        
        success_count = 0
        failed_count = 0
        no_skills_count = 0
        
        for idx, (name, url) in enumerate(operators_list, 1):
            logger.info(f"[{idx}/{len(operators_list)}] Processing: {name}")
            
            operator = scraper.get_operator_logistics_skills(name, url)
            
            if operator:
                if operator.skills:
                    try:
                        db.save_operator(operator)
                        success_count += 1
                    except Exception as e:
                        logger.error(f"Failed to save operator {name}: {e}")
                        failed_count += 1
                else:
                    logger.info(f"Operator {name} has no logistics skills")
                    no_skills_count += 1
            else:
                logger.warning(f"Failed to process operator {name}")
                failed_count += 1
        
        logger.info("=== Scraping Completed ===")
        logger.info(f"Successfully saved: {success_count} operators")
        logger.info(f"No logistics skills: {no_skills_count} operators")
        logger.info(f"Failed: {failed_count} operators")
        logger.info(f"Total processed: {len(operators_list)} operators")
        
    except Exception as e:
        logger.error(f"Fatal error: {e}", exc_info=True)
        sys.exit(1)
    
    finally:
        if db:
            db.close()
        logger.info("=== Scraper Finished ===")


if __name__ == "__main__":
    main()
