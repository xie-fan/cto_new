import logging
import sys
import argparse
from config import Config
from scraper import PRTSScraper
from database import get_database
from file_parser import OperatorFileParser

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('scraper.log', encoding='utf-8')
    ]
)

logger = logging.getLogger(__name__)


def parse_arguments():
    """解析命令行参数 / Parse command-line arguments"""
    parser = argparse.ArgumentParser(
        description='明日方舟干员后勤技能爬虫 / Arknights Logistics Skills Scraper',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例 / Examples:
  # 从PRTS Wiki在线爬取（默认方式）
  python main.py
  
  # 从本地HTML文件读取干员列表
  python main.py --file operators.html
  
  # 创建示例HTML文件
  python main.py --create-sample
  
  # 指定要爬取的干员数量限制
  python main.py --limit 10
        """
    )
    
    parser.add_argument(
        '--file', '-f',
        type=str,
        help='从HTML文件读取干员列表（包含data-zh属性的div标签）/ Read operators list from HTML file'
    )
    
    parser.add_argument(
        '--create-sample',
        action='store_true',
        help='创建示例HTML文件并退出 / Create sample HTML file and exit'
    )
    
    parser.add_argument(
        '--limit', '-l',
        type=int,
        help='限制爬取的干员数量（用于测试）/ Limit number of operators to scrape (for testing)'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='显示详细日志 / Show verbose logging'
    )
    
    parser.add_argument(
        '--db-type',
        choices=['mongodb', 'mysql'],
        help='覆盖配置文件中的数据库类型 / Override database type defined in configuration'
    )
    
    parser.add_argument(
        '--request-delay',
        type=float,
        help='覆盖请求延迟（秒）/ Override request delay in seconds'
    )
    
    parser.add_argument(
        '--no-online-fallback',
        action='store_true',
        help='仅使用本地文件，不从PRTS Wiki获取数据 / Use local file only without fetching from PRTS Wiki'
    )
    
    return parser.parse_args()


def main():
    args = parse_arguments()
    
    # 处理创建示例文件的请求
    if args.create_sample:
        parser = OperatorFileParser()
        parser.create_sample_html()
        return
    
    # 设置日志级别
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    logger.info("=== Arknights Logistics Skills Scraper Started ===")
    
    config = Config()
    
    # 应用命令行参数覆盖配置
    if args.db_type:
        config.DB_TYPE = args.db_type.lower()
    
    if args.request_delay is not None:
        config.REQUEST_DELAY = args.request_delay
    
    logger.info(f"Database type: {config.DB_TYPE}")
    logger.info(f"Request delay: {config.REQUEST_DELAY}s")
    
    db = None
    try:
        db = get_database(config)
        
        scraper = PRTSScraper(config)
        
        operators_list = []
        
        # 根据参数决定从哪里获取干员列表
        if args.file:
            logger.info(f"Reading operators from file: {args.file}")
            file_parser = OperatorFileParser(base_url=config.OPERATOR_PAGE_BASE)
            operators_list = file_parser.parse_operators_from_file(args.file)
            
            if operators_list:
                logger.info(f"Loaded {len(operators_list)} operators from file")
            else:
                if args.no_online_fallback:
                    logger.error("No operators found in the provided file and --no-online-fallback is set")
                    return
                logger.warning("No operators found in file. Falling back to PRTS Wiki")
        
        if not operators_list:
            logger.info("Fetching operators list from PRTS Wiki...")
            operators_list = scraper.get_operators_list()
        
        if not operators_list:
            logger.error("Failed to fetch operators list")
            return
        
        # 如果设置了限制，则只处理指定数量的干员
        if args.limit and args.limit > 0:
            operators_list = operators_list[:args.limit]
            logger.info(f"Limited to {len(operators_list)} operators for testing")
        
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
