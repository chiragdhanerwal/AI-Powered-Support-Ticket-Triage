import json
from pathlib import Path

_RULES_PATH = Path(__file__).parent / "rules.json"

def load_rules() -> dict:
    with open(_RULES_PATH, "r") as f:
        return json.load(f)

RULES = load_rules()
