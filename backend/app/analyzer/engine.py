from dataclasses import dataclass, field

from .classifier import classify
from .urgency import detect_urgency, get_urgency_signals
from .priority import assign_priority
from .keywords import extract_keywords
from .confidence import calculate_confidence


@dataclass
class AnalysisResult:
    category: str
    priority: str
    is_urgent: bool
    keywords: list[str]
    signals: list[str]
    confidence: float


def analyze(message: str) -> AnalysisResult:
    """
    Run the full NLP analysis pipeline on a ticket message.

    Pipeline:
    1. Classify category
    2. Detect urgency
    3. Assign priority (with custom Security escalation)
    4. Extract keywords
    5. Calculate confidence
    """
    category, primary_matches, all_matches = classify(message)
    is_urgent = detect_urgency(message)
    urgency_signals = get_urgency_signals(message)
    priority, priority_signals = assign_priority(message, category, is_urgent)
    keywords = extract_keywords(message, all_matches, urgency_signals, priority_signals)
    confidence = calculate_confidence(category, all_matches, is_urgent, priority_signals)

    return AnalysisResult(
        category=category,
        priority=priority,
        is_urgent=is_urgent,
        keywords=keywords,
        signals=urgency_signals + priority_signals,
        confidence=confidence,
    )
