"""
文件解析模块 / File Parser Module
用于从本地HTML文件中解析干员信息 / Parse operator information from local HTML files
"""

import logging
from bs4 import BeautifulSoup
from typing import List, Tuple

logger = logging.getLogger(__name__)


class OperatorFileParser:
    """解析包含干员数据的HTML文件 / Parse HTML files containing operator data"""
    
    def __init__(self, base_url: str = "https://prts.wiki/w/"):
        """
        初始化文件解析器
        
        Args:
            base_url: 用于构建完整URL的基础路径
        """
        self.base_url = base_url
    
    def parse_operators_from_file(self, filepath: str) -> List[Tuple[str, str]]:
        """
        从HTML文件中解析干员列表
        
        HTML格式示例:
        <div data-zh="12F" data-profession="术师" ...></div>
        <div data-zh="阿米娅" data-profession="术师" ...></div>
        
        Args:
            filepath: HTML文件路径
            
        Returns:
            干员列表，格式为 [(干员名称, URL), ...]
        """
        try:
            logger.info(f"Reading operators from file: {filepath}")
            
            with open(filepath, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            soup = BeautifulSoup(html_content, 'lxml')
            operators = []
            
            # 查找所有包含 data-zh 属性的 div 标签
            div_elements = soup.find_all('div', attrs={'data-zh': True})
            
            for div in div_elements:
                name = div.get('data-zh', '').strip()
                if name:
                    # 构建干员的wiki页面URL
                    url = f"{self.base_url}{name}"
                    operators.append((name, url))
                    logger.debug(f"Found operator from file: {name}")
            
            logger.info(f"Parsed {len(operators)} operators from file")
            return operators
            
        except FileNotFoundError:
            logger.error(f"File not found: {filepath}")
            return []
        except Exception as e:
            logger.error(f"Failed to parse operators from file: {e}")
            return []
    
    def parse_operators_with_attributes(self, filepath: str) -> List[dict]:
        """
        从HTML文件中解析干员列表（包含所有属性）
        
        Args:
            filepath: HTML文件路径
            
        Returns:
            干员列表，每个干员为一个字典，包含所有data-*属性
        """
        try:
            logger.info(f"Reading operators with attributes from file: {filepath}")
            
            with open(filepath, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            soup = BeautifulSoup(html_content, 'lxml')
            operators = []
            
            div_elements = soup.find_all('div', attrs={'data-zh': True})
            
            for div in div_elements:
                # 提取所有data-*属性
                operator_data = {}
                for attr_name, attr_value in div.attrs.items():
                    if attr_name.startswith('data-'):
                        # 移除 'data-' 前缀
                        key = attr_name[5:]
                        operator_data[key] = attr_value
                
                if 'zh' in operator_data:  # 确保有名称
                    operator_data['url'] = f"{self.base_url}{operator_data['zh']}"
                    operators.append(operator_data)
                    logger.debug(f"Found operator: {operator_data.get('zh')} "
                               f"(profession: {operator_data.get('profession', 'N/A')})")
            
            logger.info(f"Parsed {len(operators)} operators with attributes from file")
            return operators
            
        except FileNotFoundError:
            logger.error(f"File not found: {filepath}")
            return []
        except Exception as e:
            logger.error(f"Failed to parse operators from file: {e}")
            return []
    
    def create_sample_html(self, output_path: str = "operators_sample.html"):
        """
        创建示例HTML文件，展示预期的数据格式
        
        Args:
            output_path: 输出文件路径
        """
        sample_html = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>明日方舟干员数据 / Arknights Operators Data</title>
</head>
<body>
    <h1>干员列表 / Operators List</h1>
    
    <!-- 示例：每个干员用一个div标签表示，data-zh属性为干员名称 -->
    <!-- Example: Each operator is represented by a div tag with data-zh attribute as the operator name -->
    
    <div data-zh="12F" data-profession="术师" data-rarity="2"></div>
    <div data-zh="阿米娅" data-profession="术师" data-rarity="5"></div>
    <div data-zh="能天使" data-profession="狙击" data-rarity="6"></div>
    <div data-zh="德克萨斯" data-profession="先锋" data-rarity="5"></div>
    <div data-zh="艾雅法拉" data-profession="术师" data-rarity="6"></div>
    <div data-zh="推进之王" data-profession="特种" data-rarity="5"></div>
    <div data-zh="夜莺" data-profession="医疗" data-rarity="6"></div>
    <div data-zh="银灰" data-profession="近卫" data-rarity="6"></div>
    <div data-zh="史尔特尔" data-profession="近卫" data-rarity="6"></div>
    <div data-zh="陈" data-profession="近卫" data-rarity="6"></div>
    
    <!-- 可以添加更多干员 / Add more operators here -->
    
</body>
</html>
"""
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(sample_html)
            logger.info(f"Sample HTML file created: {output_path}")
            print(f"✓ 示例HTML文件已创建: {output_path}")
            print(f"✓ Sample HTML file created: {output_path}")
        except Exception as e:
            logger.error(f"Failed to create sample HTML: {e}")
            print(f"✗ 创建示例文件失败: {e}")
