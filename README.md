# Proctor Risk Score Calculator

A FastAPI-based REST API that calculates a risk score for candidates based on proctoring violations detected during online exams.

## Scoring Formula

Each violation is scored as:
weighted_score = severity × weight × repeat_penalty

- Repeat penalty = 1 + (count - 1) × 0.1 for each repeated violation type
- Final score is normalized by violation count and capped at 1.0
- Score >= 0.6 → flagged | Score < 0.6 → clear

## Violation Weights

| Type | Weight |
|------|--------|
| phone | 1.2 |
| tab_switch | 0.8 |
| multiple_person | 1.0 |
| looking_away | 0.6 |
| unknown | 1.0 |

## How to Run

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

Open Swagger UI at: http://127.0.0.1:8000/docs

## Input / Output

**Input:**
```json
{
  "violations": [
    {"type": "phone", "severity": 0.8},
    {"type": "tab_switch", "severity": 0.5}
  ]
}
```

**Output:**
```json
{
  "risk_score": 0.72,
  "status": "flagged"
}
```