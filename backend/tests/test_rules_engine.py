from app.rules_engine import apply_rules

def test_rule_detection():
    text = "This is confidential. My SSN is 123-45-6789."
    flagged = apply_rules(text)
    assert len(flagged) == 2