from dataclasses import dataclass
from typing import List, Optional


@dataclass
class LogisticsSkill:
    skill_name: str
    condition: Optional[str]
    room: str
    description: str
    
    def to_dict(self):
        return {
            'skill_name': self.skill_name,
            'condition': self.condition,
            'room': self.room,
            'description': self.description
        }


@dataclass
class Operator:
    name: str
    url: str
    skills: List[LogisticsSkill]
    
    def to_dict(self):
        return {
            'name': self.name,
            'url': self.url,
            'skills': [skill.to_dict() for skill in self.skills]
        }
