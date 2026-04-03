from .config import RULES


def classify(message: str) -> tuple[str, list[str], dict[str, list[str]]]:
    """
    Classify a message into a category.

    Returns:
        (category, matched_keywords, all_matches_by_category)
    """
    msg_lower = message.lower()
    scores: dict[str, float] = {}
    matches: dict[str, list[str]] = {}

    for category, cfg in RULES["categories"].items():
        found = [kw for kw in cfg["keywords"] if kw in msg_lower]
        if found:
            scores[category] = len(found) * cfg.get("weight", 1.0)
            matches[category] = found

    # Custom Rule: Security escalation takes absolute priority
    if "Security" in scores and scores["Security"] > 0:
        return "Security", matches["Security"], matches

    if not scores:
        return "Other", [], matches

    best_category = max(scores, key=lambda c: scores[c])
    return best_category, matches.get(best_category, []), matches
