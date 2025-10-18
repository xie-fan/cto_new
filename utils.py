import json
import csv
from typing import List
from models import Operator


def export_to_json(operators: List[Operator], filepath: str):
    data = [op.to_dict() for op in operators]
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Exported {len(operators)} operators to {filepath}")


def export_to_csv(operators: List[Operator], filepath: str):
    with open(filepath, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Operator', 'URL', 'Skill Name', 'Condition', 'Room', 'Description'])
        
        for operator in operators:
            for skill in operator.skills:
                writer.writerow([
                    operator.name,
                    operator.url,
                    skill.skill_name,
                    skill.condition or '',
                    skill.room,
                    skill.description
                ])
    
    print(f"Exported {len(operators)} operators to {filepath}")


def print_statistics(operators: List[Operator]):
    total_operators = len(operators)
    operators_with_skills = sum(1 for op in operators if op.skills)
    operators_without_skills = total_operators - operators_with_skills
    total_skills = sum(len(op.skills) for op in operators)
    
    room_counts = {}
    conditional_skills = 0
    
    for operator in operators:
        for skill in operator.skills:
            room_counts[skill.room] = room_counts.get(skill.room, 0) + 1
            if skill.condition:
                conditional_skills += 1
    
    print("\n=== Statistics ===")
    print(f"Total operators: {total_operators}")
    print(f"Operators with skills: {operators_with_skills}")
    print(f"Operators without skills: {operators_without_skills}")
    print(f"Total skills: {total_skills}")
    print(f"Skills with conditions: {conditional_skills}")
    
    if operators_with_skills > 0:
        avg_skills = total_skills / operators_with_skills
        print(f"Average skills per operator (with skills): {avg_skills:.2f}")
    
    print("\n=== Skills by Room ===")
    for room, count in sorted(room_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"{room}: {count}")
