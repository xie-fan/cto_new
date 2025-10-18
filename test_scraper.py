import logging
import tempfile
import os
from config import Config
from scraper import PRTSScraper
from file_parser import OperatorFileParser

logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def test_file_parser():
    logger.info("Testing file parser...")
    sample_html = """
    <html>
        <body>
            <div data-zh="12F" data-profession="术师"></div>
            <div data-zh="阿米娅" data-profession="术师"></div>
            <div data-zh="能天使" data-profession="狙击"></div>
        </body>
    </html>
    """
    
    tmp_file = tempfile.NamedTemporaryFile('w', encoding='utf-8', delete=False, suffix='.html')
    try:
        tmp_file.write(sample_html)
        tmp_file.close()
        
        parser = OperatorFileParser()
        operators = parser.parse_operators_from_file(tmp_file.name)
        
        if len(operators) == 3 and operators[0][0] == "12F":
            logger.info(f"Parsed {len(operators)} operators from file successfully")
            return True
        else:
            logger.error("File parser did not return expected results")
            return False
    except Exception as e:
        logger.error(f"File parser test failed: {e}")
        return False
    finally:
        try:
            os.unlink(tmp_file.name)
        except OSError:
            pass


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
    
    if not test_file_parser():
        success = False
    
    logger.info("")
    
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
