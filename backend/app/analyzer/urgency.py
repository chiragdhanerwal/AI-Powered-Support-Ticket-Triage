from .config import RULES


def detect_urgency(message: str) -> bool:
    """Return True if the message contains any urgency keyword."""
    msg_lower = message.lower()
    for keyword in RULES["urgency"]["keywords"]:
        if keyword in msg_lower:
            return True
    return False


def get_urgency_signals(message: str) -> list[str]:
    """Return list of urgency keywords found in the message."""
    msg_lower = message.lower()
    return [kw for kw in RULES["urgency"]["keywords"] if kw in msg_lower]
