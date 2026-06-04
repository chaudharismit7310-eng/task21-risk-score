WEIGHTS = {
    "phone": 1.2,
    "tab_switch": 0.8,
    "multiple_person": 1.0,
    "looking_away": 0.6,
    "default": 1.0
}

FLAGGED_THRESHOLD = 0.6

def calculate_risk(violations):
    # Edge case: no violations
    if not violations:
        return {"risk_score": 0.0, "status": "clear"}

    weighted_sum = 0
    type_counts = {}

    for v in violations:
        weight = WEIGHTS.get(v.type, WEIGHTS["default"])

        # Penalty for repeated violations
        type_counts[v.type] = type_counts.get(v.type, 0) + 1
        repeat_penalty = 1 + (type_counts[v.type] - 1) * 0.1

        weighted_sum += v.severity * weight * repeat_penalty

    # Normalize and cap at 1.0
    risk_score = round(min(1.0, weighted_sum / len(violations)), 2)
    status = "flagged" if risk_score >= FLAGGED_THRESHOLD else "clear"

    return {"risk_score": risk_score, "status": status}