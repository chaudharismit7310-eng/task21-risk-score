from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_no_violations():
    res = client.post("/risk-score", json={"violations": []})
    assert res.json()["risk_score"] == 0.0
    assert res.json()["status"] == "clear"

def test_high_severity_flagged():
    res = client.post("/risk-score", json={
        "violations": [
            {"type": "phone", "severity": 0.9},
            {"type": "tab_switch", "severity": 0.8}
        ]
    })
    assert res.json()["status"] == "flagged"

def test_low_severity_clear():
    res = client.post("/risk-score", json={
        "violations": [
            {"type": "looking_away", "severity": 0.2}
        ]
    })
    assert res.json()["status"] == "clear"

def test_repeated_violation():
    res = client.post("/risk-score", json={
        "violations": [
            {"type": "phone", "severity": 0.5},
            {"type": "phone", "severity": 0.5}
        ]
    })
    # Repeated violation should increase score
    assert res.json()["risk_score"] > 0.5

def test_score_never_exceeds_one():
    res = client.post("/risk-score", json={
        "violations": [
            {"type": "phone", "severity": 1.0},
            {"type": "phone", "severity": 1.0},
            {"type": "phone", "severity": 1.0}
        ]
    })
    assert res.json()["risk_score"] <= 1.0