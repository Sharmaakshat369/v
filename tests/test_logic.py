from app.logic.contradiction import detect_contradictions
from app.logic.decision import make_decision


def test_contradiction_detection():
    text = "Revenue is 5 million. Another report says revenue is 2 million."

    contradictions = detect_contradictions(text)

    assert len(contradictions) > 0
    print("✅ Contradiction detection passed")


def test_decision_fail():
    contradictions = ["Mismatch detected: 5 vs 2"]
    risks_text = "High risk due to debt"

    decision = make_decision(contradictions, risks_text)

    assert decision["verdict"] == "FAIL"
    print("✅ FAIL decision test passed")


def test_decision_pass():
    contradictions = []
    risks_text = "Stable growth and good margins"

    decision = make_decision(contradictions, risks_text)

    assert decision["verdict"] == "PASS"
    print("✅ PASS decision test passed")


if __name__ == "__main__":
    test_contradiction_detection()
    test_decision_fail()
    test_decision_pass()