from .config import RULES
from .urgency import detect_urgency
from .classifier import classify


def assign_priority(message: str, category: str, is_urgent: bool) -> tuple[str, list[str]]:
    """
    Assign priority P0–P3 based on signals and urgency.

    Custom Rule: Security category always → P0.
    Returns (priority, matched_signals)
    """
    # Custom Security Escalation Rule
    if category == "Security":
        return "P0", ["security-escalation"]

    msg_lower = message.lower()
    priority_rules = RULES["priority"]
    matched_signals: list[str] = []

    for level in ["P0", "P1", "P2", "P3"]:
        found = [s for s in priority_rules[level]["signals"] if s in msg_lower]
        if found:
            matched_signals.extend(found)
            return level, matched_signals

    # Urgency bumps up to P1 if no priority signal found
    if is_urgent:
        return "P1", ["urgency-detected"]

    return "P2", []
