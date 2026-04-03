import sys
import os
import pytest

# Allow importing from backend/app
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from app.analyzer.classifier import classify
from app.analyzer.urgency import detect_urgency, get_urgency_signals
from app.analyzer.priority import assign_priority
from app.analyzer.confidence import calculate_confidence
from app.analyzer.engine import analyze


# ─── Classifier Tests ────────────────────────────────────────────────────────

class TestClassifier:
    def test_billing_category(self):
        cat, _, _ = classify("I was overcharged on my invoice last month")
        assert cat == "Billing"

    def test_technical_category(self):
        cat, _, _ = classify("The app crashes every time I open the dashboard")
        assert cat == "Technical"

    def test_account_category(self):
        cat, _, _ = classify("I need to delete my account and update my username preferences")
        assert cat == "Account"

    def test_feature_request_category(self):
        cat, _, _ = classify("I would like a dark mode option in the settings")
        assert cat == "Feature Request"

    def test_other_category(self):
        cat, _, _ = classify("Hello there, just checking in")
        assert cat == "Other"

    def test_security_category(self):
        cat, _, _ = classify("I think my account was hacked and compromised")
        assert cat == "Security"

    def test_security_priority_over_billing(self):
        """Security rule should dominate even if billing keywords appear."""
        cat, _, _ = classify("My billing info was leaked in a data breach")
        assert cat == "Security"


# ─── Urgency Tests ────────────────────────────────────────────────────────────

class TestUrgency:
    def test_urgent_keyword_detected(self):
        assert detect_urgency("This is urgent, please help ASAP") is True

    def test_critical_keyword_detected(self):
        assert detect_urgency("The system is critical and down right now") is True

    def test_no_urgency(self):
        assert detect_urgency("I have a small question about my invoice") is False

    def test_urgency_signals_listed(self):
        signals = get_urgency_signals("I need help asap, it is an emergency")
        assert "asap" in signals


# ─── Priority Tests ───────────────────────────────────────────────────────────

class TestPriority:
    def test_p0_priority_signal(self):
        priority, _ = assign_priority("production is down completely", "Technical", False)
        assert priority == "P0"

    def test_p1_priority_signal(self):
        priority, _ = assign_priority("this feature is completely broken and not functioning for many users", "Technical", False)
        assert priority == "P1"

    def test_p2_priority_signal(self):
        priority, _ = assign_priority("the page loads very slow sometimes", "Technical", False)
        assert priority == "P2"

    def test_p3_priority_signal(self):
        priority, _ = assign_priority("minor typo in the sidebar text", "Other", False)
        assert priority == "P3"

    def test_urgency_bumps_to_p1(self):
        priority, signals = assign_priority("I need help with my account password", "Account", True)
        assert priority == "P1"
        assert "urgency-detected" in signals

    def test_security_always_p0(self):
        """Custom rule: Security category is always escalated to P0."""
        priority, signals = assign_priority("minor cosmetic issue", "Security", False)
        assert priority == "P0"
        assert "security-escalation" in signals

    def test_security_overrides_p3_signals(self):
        priority, _ = assign_priority("eventually fix this minor security suggestion", "Security", False)
        assert priority == "P0"


# ─── Confidence Tests ─────────────────────────────────────────────────────────

class TestConfidence:
    def test_confidence_between_0_and_1(self):
        result = analyze("I was double charged on my invoice")
        assert 0.0 <= result.confidence <= 1.0

    def test_security_confidence_high(self):
        result = analyze("Our database was hacked and data was leaked")
        assert result.confidence >= 0.85

    def test_other_confidence_low(self):
        result = analyze("Random sentence with no relevant terms")
        assert result.confidence <= 0.2


# ─── Engine Integration Tests ─────────────────────────────────────────────────

class TestEngine:
    def test_full_billing_analysis(self):
        result = analyze("I received an incorrect invoice and was overcharged")
        assert result.category == "Billing"
        assert result.priority in ["P0", "P1", "P2", "P3"]
        assert isinstance(result.keywords, list)
        assert isinstance(result.is_urgent, bool)

    def test_security_escalation_integration(self):
        """End-to-end: security ticket gets P0 regardless of other signals."""
        result = analyze("Someone unauthorized accessed my account with a brute force attack")
        assert result.category == "Security"
        assert result.priority == "P0"
        assert result.confidence >= 0.85

    def test_urgent_technical_ticket(self):
        result = analyze("Our production server is down, this is critical and urgent!")
        assert result.priority == "P0"
        assert result.is_urgent is True

    def test_empty_ticket_falls_to_other(self):
        result = analyze("hello")
        assert result.category == "Other"
