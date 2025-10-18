"""
示例脚本：演示如何使用爬虫的各个组件
Example script: Demonstrates how to use different components of the scraper
"""

import logging
from config import Config
from scraper import PRTSScraper
from models import Operator, LogisticsSkill
from database import get_database

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def example_1_fetch_operators_list():
    """示例1: 获取干员列表"""
    print("\n=== 示例1: 获取干员列表 ===\n")
    
    config = Config()
    scraper = PRTSScraper(config)
    
    operators = scraper.get_operators_list()
    
    print(f"找到 {len(operators)} 个干员")
    print("\n前10个干员:")
    for i, (name, url) in enumerate(operators[:10], 1):
        print(f"{i}. {name}")
        print(f"   URL: {url}")


def example_2_fetch_single_operator():
    """示例2: 获取单个干员的后勤技能"""
    print("\n=== 示例2: 获取单个干员的后勤技能 ===\n")
    
    config = Config()
    scraper = PRTSScraper(config)
    
    operator_name = "阿米娅"
    operator_url = "https://prts.wiki/w/阿米娅"
    
    print(f"正在获取 {operator_name} 的后勤技能...")
    
    operator = scraper.get_operator_logistics_skills(operator_name, operator_url)
    
    if operator:
        print(f"\n干员: {operator.name}")
        print(f"技能数量: {len(operator.skills)}")
        
        for i, skill in enumerate(operator.skills, 1):
            print(f"\n技能 {i}:")
            print(f"  名称: {skill.skill_name}")
            print(f"  房间: {skill.room}")
            print(f"  条件: {skill.condition or '无'}")
            print(f"  描述: {skill.description}")
    else:
        print("获取失败")


def example_3_save_to_database():
    """示例3: 保存干员到数据库"""
    print("\n=== 示例3: 保存干员到数据库 ===\n")
    
    config = Config()
    db = get_database(config)
    
    skill = LogisticsSkill(
        skill_name="测试技能",
        condition="精英化2",
        room="制造站",
        description="这是一个测试技能"
    )
    
    operator = Operator(
        name="测试干员",
        url="https://prts.wiki/w/测试",
        skills=[skill]
    )
    
    print(f"保存干员: {operator.name}")
    db.save_operator(operator)
    print("保存成功!")
    
    db.close()


def example_4_batch_scrape():
    """示例4: 批量爬取指定干员"""
    print("\n=== 示例4: 批量爬取指定干员 ===\n")
    
    config = Config()
    scraper = PRTSScraper(config)
    db = get_database(config)
    
    target_operators = [
        ("阿米娅", "https://prts.wiki/w/阿米娅"),
        ("能天使", "https://prts.wiki/w/能天使"),
        ("德克萨斯", "https://prts.wiki/w/德克萨斯"),
    ]
    
    print(f"准备爬取 {len(target_operators)} 个干员\n")
    
    for i, (name, url) in enumerate(target_operators, 1):
        print(f"[{i}/{len(target_operators)}] 处理: {name}")
        
        operator = scraper.get_operator_logistics_skills(name, url)
        
        if operator and operator.skills:
            db.save_operator(operator)
            print(f"  ✓ 保存成功，{len(operator.skills)} 个技能")
        elif operator:
            print(f"  - 无后勤技能")
        else:
            print(f"  ✗ 获取失败")
    
    db.close()
    print("\n批量爬取完成!")


def example_5_query_database_mongodb():
    """示例5: 查询 MongoDB 数据库"""
    print("\n=== 示例5: 查询 MongoDB 数据库 ===\n")
    
    config = Config()
    
    if config.DB_TYPE.lower() != 'mongodb':
        print("此示例需要 MongoDB，请修改 .env 文件中的 DB_TYPE=mongodb")
        return
    
    from pymongo import MongoClient
    
    client = MongoClient(config.MONGODB_URI)
    db = client[config.MONGODB_DATABASE]
    collection = db['operators']
    
    print("1. 统计干员数量")
    total = collection.count_documents({})
    print(f"   总数: {total}")
    
    print("\n2. 查询有制造站技能的干员")
    results = collection.find({"skills.room": "制造站"}).limit(5)
    for doc in results:
        print(f"   - {doc['name']}")
    
    print("\n3. 查询有条件技能的干员")
    results = collection.find({"skills.condition": {"$ne": None}}).limit(5)
    for doc in results:
        print(f"   - {doc['name']}")
        for skill in doc.get('skills', []):
            if skill.get('condition'):
                print(f"     条件: {skill['condition']}")
    
    client.close()


def example_6_query_database_mysql():
    """示例6: 查询 MySQL 数据库"""
    print("\n=== 示例6: 查询 MySQL 数据库 ===\n")
    
    config = Config()
    
    if config.DB_TYPE.lower() != 'mysql':
        print("此示例需要 MySQL，请修改 .env 文件中的 DB_TYPE=mysql")
        return
    
    import pymysql
    
    conn = pymysql.connect(
        host=config.MYSQL_HOST,
        port=config.MYSQL_PORT,
        user=config.MYSQL_USER,
        password=config.MYSQL_PASSWORD,
        database=config.MYSQL_DATABASE,
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    
    cursor = conn.cursor()
    
    print("1. 统计干员数量")
    cursor.execute("SELECT COUNT(*) as count FROM operators")
    result = cursor.fetchone()
    print(f"   总数: {result['count']}")
    
    print("\n2. 查询技能最多的干员")
    cursor.execute("""
        SELECT o.name, COUNT(ls.id) as skill_count
        FROM operators o
        LEFT JOIN logistics_skills ls ON o.id = ls.operator_id
        GROUP BY o.id, o.name
        ORDER BY skill_count DESC
        LIMIT 5
    """)
    results = cursor.fetchall()
    for row in results:
        print(f"   - {row['name']}: {row['skill_count']} 个技能")
    
    print("\n3. 查询制造站技能")
    cursor.execute("""
        SELECT o.name, ls.skill_name
        FROM operators o
        JOIN logistics_skills ls ON o.id = ls.operator_id
        WHERE ls.room LIKE '%制造站%'
        LIMIT 5
    """)
    results = cursor.fetchall()
    for row in results:
        print(f"   - {row['name']}: {row['skill_name']}")
    
    cursor.close()
    conn.close()


def main():
    """运行所有示例"""
    print("=" * 60)
    print("明日方舟干员后勤技能爬虫 - 示例脚本")
    print("Arknights Logistics Skills Scraper - Examples")
    print("=" * 60)
    
    examples = [
        ("获取干员列表", example_1_fetch_operators_list),
        ("获取单个干员", example_2_fetch_single_operator),
        ("保存到数据库", example_3_save_to_database),
        ("批量爬取", example_4_batch_scrape),
        ("查询 MongoDB", example_5_query_database_mongodb),
        ("查询 MySQL", example_6_query_database_mysql),
    ]
    
    print("\n可用示例:")
    for i, (name, _) in enumerate(examples, 1):
        print(f"{i}. {name}")
    
    print("\n输入示例编号运行（按 Enter 运行全部，输入 q 退出）:")
    choice = input("> ").strip()
    
    if choice.lower() == 'q':
        print("退出")
        return
    
    try:
        if choice == "":
            for name, func in examples:
                try:
                    func()
                except Exception as e:
                    logger.error(f"示例 '{name}' 运行失败: {e}")
        else:
            idx = int(choice) - 1
            if 0 <= idx < len(examples):
                examples[idx][1]()
            else:
                print("无效的编号")
    except ValueError:
        print("无效的输入")
    except KeyboardInterrupt:
        print("\n\n中断执行")
    except Exception as e:
        logger.error(f"执行失败: {e}", exc_info=True)


if __name__ == "__main__":
    main()
