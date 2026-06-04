from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from calculator import calculate_risk

app = FastAPI()

class Violation(BaseModel):
    type: str
    severity: float

class ViolationInput(BaseModel):
    violations: List[Violation]

@app.post("/risk-score")
def get_risk_score(data: ViolationInput):
    return calculate_risk(data.violations)