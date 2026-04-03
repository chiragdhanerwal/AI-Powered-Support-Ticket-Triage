from .config import RULES


def calculate_confidence(
    category: str,
    category_matches: dict[str, list[str]],
    is_urgent: bool,
    priority_signals: list[str],
) -> float:
    """
    Calculate confidence score between 0.0 and 1.0.

    Logic:
    - Base: proportion of matched keywords vs total category keywords
    - Bonus: +0.15 if urgency detected, +0.10 if priority signal found
    - Security category gets a boosted floor of 0.85
    """
    if category == "Security":
        return min(1.0, 0.85 + len(category_matches.get("Security", [])) * 0.02)

    if category == "Other":
        return 0.1

    total_kws = len(RULES["categories"].get(category, {}).get("keywords", []))
    matched = len(category_matches.get(category, []))

    base = matched / total_kws if total_kws > 0 else 0.0
    bonus = (0.15 if is_urgent else 0.0) + (0.10 if priority_signals else 0.0)

    return round(min(1.0, base + bonus), 4)
