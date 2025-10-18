import requests
from bs4 import BeautifulSoup
import time
import logging
from typing import List, Optional, Tuple
from models import Operator, LogisticsSkill
from config import Config

logger = logging.getLogger(__name__)


class PRTSScraper:
    def __init__(self, config: Config):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': config.USER_AGENT,
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8'
        })
    
    def _get_page(self, url: str) -> Optional[BeautifulSoup]:
        try:
            logger.info(f"Fetching: {url}")
            response = self.session.get(url, timeout=30)
            response.raise_for_status()
            response.encoding = 'utf-8'
            time.sleep(self.config.REQUEST_DELAY)
            return BeautifulSoup(response.text, 'lxml')
        except requests.RequestException as e:
            logger.error(f"Failed to fetch {url}: {e}")
            return None
    
    def get_operators_list(self) -> List[Tuple[str, str]]:
        soup = self._get_page(self.config.OPERATORS_LIST_URL)
        if not soup:
            return []
        
        operators = []
        
        try:
            operator_tables = soup.find_all('table', class_='wikitable')
            
            for table in operator_tables:
                rows = table.find_all('tr')
                for row in rows[1:]:
                    cells = row.find_all('td')
                    if len(cells) >= 2:
                        name_cell = cells[1]
                        link = name_cell.find('a')
                        if link and link.get('href'):
                            name = link.get('title', '').strip()
                            href = link.get('href', '').strip()
                            
                            if name and href and not href.startswith('#'):
                                full_url = self.config.BASE_URL + href if href.startswith('/') else href
                                operators.append((name, full_url))
                                logger.debug(f"Found operator: {name}")
            
            logger.info(f"Found {len(operators)} operators")
            return operators
            
        except Exception as e:
            logger.error(f"Failed to parse operators list: {e}")
            return []
    
    def get_operator_logistics_skills(self, name: str, url: str) -> Optional[Operator]:
        soup = self._get_page(url)
        if not soup:
            return None
        
        try:
            skills = self._extract_logistics_skills(soup)
            logger.info(f"Extracted {len(skills)} logistics skills for {name}")
            return Operator(name=name, url=url, skills=skills)
        except Exception as e:
            logger.error(f"Failed to extract skills for {name}: {e}")
            return None
    
    def _extract_logistics_skills(self, soup: BeautifulSoup) -> List[LogisticsSkill]:
        skills = []
        
        try:
            logistics_section = None
            for heading in soup.find_all(['h2', 'h3']):
                span = heading.find('span', id='后勤技能')
                if not span:
                    span = heading.find('span', string='后勤技能')
                if span:
                    logistics_section = heading
                    break
            
            if not logistics_section:
                logger.debug("No logistics skills section found")
                return skills
            
            current = logistics_section.find_next_sibling()
            while current and current.name not in ['h2', 'h3']:
                if current.name == 'table' and 'wikitable' in current.get('class', []):
                    skills.extend(self._parse_logistics_table(current))
                current = current.find_next_sibling()
        
        except Exception as e:
            logger.error(f"Error extracting logistics skills: {e}")
        
        return skills
    
    def _parse_logistics_table(self, table) -> List[LogisticsSkill]:
        skills = []
        
        try:
            headers = []
            header_row = table.find('tr')
            if header_row:
                for th in header_row.find_all(['th', 'td']):
                    headers.append(th.get_text(strip=True))
            
            if not headers:
                return skills
            
            skill_col_idx = None
            condition_col_idx = None
            room_col_idx = None
            desc_col_idx = None
            
            for idx, header in enumerate(headers):
                header_lower = header.lower()
                if '技能' in header or 'skill' in header_lower:
                    if skill_col_idx is None:
                        skill_col_idx = idx
                elif '条件' in header or 'condition' in header_lower:
                    condition_col_idx = idx
                elif '房间' in header or 'room' in header_lower:
                    room_col_idx = idx
                elif '描述' in header or '效果' in header or 'description' in header_lower:
                    desc_col_idx = idx
            
            rows = table.find_all('tr')[1:]
            
            for row in rows:
                cells = row.find_all(['td', 'th'])
                if not cells:
                    continue
                
                skill_name = ''
                condition = None
                room = ''
                description = ''
                
                if skill_col_idx is not None and skill_col_idx < len(cells):
                    skill_name = self._clean_text(cells[skill_col_idx].get_text())
                
                if condition_col_idx is not None and condition_col_idx < len(cells):
                    condition_text = self._clean_text(cells[condition_col_idx].get_text())
                    if condition_text and condition_text != '-' and condition_text != '无':
                        condition = condition_text
                
                if room_col_idx is not None and room_col_idx < len(cells):
                    room = self._clean_text(cells[room_col_idx].get_text())
                
                if desc_col_idx is not None and desc_col_idx < len(cells):
                    description = self._clean_text(cells[desc_col_idx].get_text())
                
                if skill_name and room and description:
                    skills.append(LogisticsSkill(
                        skill_name=skill_name,
                        condition=condition,
                        room=room,
                        description=description
                    ))
                    logger.debug(f"Parsed skill: {skill_name} - {room}")
                elif not skill_name:
                    for i, cell in enumerate(cells):
                        text = self._clean_text(cell.get_text())
                        if text and i == 0:
                            skill_name = text
                        elif text and ('制造站' in text or '贸易站' in text or '发电站' in text or 
                                      '宿舍' in text or '控制中枢' in text or '会客室' in text or 
                                      '加工站' in text or '训练室' in text or '办公室' in text):
                            room = text
                        elif text and len(text) > 10 and not room:
                            description = text
                        elif text and len(text) > 10 and room and not description:
                            description = text
                    
                    if skill_name and room and description:
                        skills.append(LogisticsSkill(
                            skill_name=skill_name,
                            condition=condition,
                            room=room,
                            description=description
                        ))
                        logger.debug(f"Parsed skill (fallback): {skill_name} - {room}")
        
        except Exception as e:
            logger.error(f"Error parsing logistics table: {e}")
        
        return skills
    
    def _clean_text(self, text: str) -> str:
        if not text:
            return ''
        text = text.strip()
        text = ' '.join(text.split())
        return text
