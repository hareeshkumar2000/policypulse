import re
import json
from typing import List, Dict

with open("app/data/rules.json") as f:
    RULES = json.load(f)

def apply_rules(text: str) -> List[Dict]:
    flagged = []
    lines = text.split('\n')
    for i, line in enumerate(lines):
        for rule in RULES:
            if re.search(rule['pattern'], line, re.IGNORECASE):
                flagged.append({
                    "line": line.strip(),
                    "line_number": i + 1,
                    "rule_id": rule['id'],
                    "description": rule['description']
                })
    return flagged