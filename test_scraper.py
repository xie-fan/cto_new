import logging
from config import Config
from scraper import PRTSScraper

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def test_operators_list():
    logger.info("Testing operators list fetching...")
    config = Config()
    scraper = PRTSScraper(config)
    
    operators = scraper.get_operators_list()
    
    if operators:
        logger.info(f"Successfully fetched {len(operators)} operators")
        logger.info("First 5 operators:")
        for name, url in operators[:5]:
            logger.info(f"  - {name}: {url}")
        return True
    else:
        logger.error("Failed to fetch operators list")
        return False


def test_operator_details():
    logger.info("Testing operator details fetching...")
    config = Config()
    scraper = PRTSScraper(config)
    
    test_operator_name = "阿米娅"
    test_operator_url = "https://prts.wiki/w/阿米娅"
    
    operator = scraper.get_operator_logistics_skills(test_operator_name, test_operator_url)
    
    if operator:
        logger.info(f"Successfully fetched operator: {operator.name}")
        logger.info(f"Number of logistics skills: {len(operator.skills)}")
        for skill in operator.skills:
            logger.info(f"  - {skill.skill_name}")
            logger.info(f"    Room: {skill.room}")
            logger.info(f"    Condition: {skill.condition}")
            logger.info(f"    Description: {skill.description[:50]}...")
        return True
    else:
        logger.error("Failed to fetch operator details")
        return False


if __name__ == "__main__":
    logger.info("=== Starting Scraper Tests ===")
    
    success = True
    
    if not test_operators_list():
        success = False
    
    logger.info("")
    
    if not test_operator_details():
        success = False
    
    logger.info("")
    
    if success:
        logger.info("=== All Tests Passed ===")
    else:
        logger.error("=== Some Tests Failed ===")
