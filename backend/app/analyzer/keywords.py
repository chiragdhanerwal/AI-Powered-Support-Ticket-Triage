def extract_keywords(
    message: str,
    category_matches: dict[str, list[str]],
    urgency_signals: list[str],
    priority_signals: list[str],
) -> list[str]:
    """
    Aggregate all matched keywords into a deduplicated list.
    """
    seen: set[str] = set()
    result: list[str] = []

    for kwlist in category_matches.values():
        for kw in kwlist:
            if kw not in seen:
                seen.add(kw)
                result.append(kw)

    for kw in urgency_signals + priority_signals:
        if kw not in seen:
            seen.add(kw)
            result.append(kw)

    return result
