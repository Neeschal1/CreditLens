"""FastAPI backend for CreditLens Credit Risk Assessment."""

import os
import json
import numpy as np
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
import joblib
from typing import List

# Load model and scaler
model_path = os.path.join(os.path.dirname(__file__), "..", "app", "credit_model.pkl")
scaler_path = os.path.join(os.path.dirname(__file__), "..", "app", "scaler.pkl")
cols_path = os.path.join(os.path.dirname(__file__), "..", "app", "feature_cols.json")

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)
with open(cols_path, "r") as f:
    feature_cols = json.load(f)

app = FastAPI(title="CreditLens API", version="1.0.0")


# Pydantic model for input
class BorrowerInput(BaseModel):
    age: int = Field(..., ge=18, le=70, description="Borrower's age in years")
    monthly_income: int = Field(
        ..., ge=1000, le=500000, description="Monthly income in NPR"
    )
    loan_amount: int = Field(
        ..., ge=10000, le=2000000, description="Loan amount requested in NPR"
    )
    existing_debt: int = Field(
        ..., ge=0, le=1000000, description="Existing debt in NPR"
    )
    employment_years: float = Field(..., ge=0, le=40, description="Employment years")
    credit_history: str = Field(..., description="Credit history (Good, Fair, Bad)")
    loan_duration: int = Field(..., ge=6, le=60, description="Loan duration in months")


# Pydantic model for output
class RiskOutput(BaseModel):
    default_probability: float = Field(
        ..., ge=0, le=1, description="Probability of default"
    )
    risk_classification: str = Field(..., description="Low/Medium/High risk")
    contributing_factors: List[str] = Field(
        ..., description="Key factors contributing to risk score"
    )
    explanation: str = Field(..., description="Human-readable explanation")


# Mapping credit history
credit_map = {"Good": -0.1, "Fair": 0.0, "Bad": 0.2}


@app.get("/")
def root():
    return {"message": "CreditLens API is running", "version": "1.0.0"}


@app.post("/predict", response_model=RiskOutput)
def predict_risk(borrower: BorrowerInput):
    try:
        # Prepare features
        age = borrower.age
        monthly_income = borrower.monthly_income
        loan_amount = borrower.loan_amount
        existing_debt = borrower.existing_debt
        employment_years = borrower.employment_years
        credit_history_encoded = credit_map.get(borrower.credit_history, 0)
        loan_duration = borrower.loan_duration

        # Create feature array in the same order as training
        features = np.array(
            [
                [
                    age,
                    monthly_income,
                    loan_amount,
                    existing_debt,
                    employment_years,
                    credit_history_encoded,
                    loan_duration,
                ]
            ]
        )

        # Scale features
        features_scaled = scaler.transform(features)

        # Predict probability
        default_probability = float(model.predict_proba(features_scaled)[0, 1])

        # Risk classification
        if default_probability < 0.3:
            risk_classification = "Low"
        elif default_probability < 0.7:
            risk_classification = "Medium"
        else:
            risk_classification = "High"

        # Determine contributing factors
        contributing_factors = []
        if existing_debt > monthly_income * 2:
            contributing_factors.append("Existing debt is high relative to income")
        if loan_amount > monthly_income * 5:
            contributing_factors.append("Loan amount is high relative to income")
        if credit_history_encoded > 0:
            contributing_factors.append(f"Credit history is {borrower.credit_history}")
        if employment_years < 2:
            contributing_factors.append("Short employment stability")
        if age > 60:
            contributing_factors.append("Advanced age may affect repayment capacity")

        # Generate explanation
        explanation = f"Based on your financial profile, the predicted default probability is {default_probability:.1%}. "
        if contributing_factors:
            explanation += "Key factors: " + "; ".join(contributing_factors) + ". "
        explanation += f"Your risk classification is {risk_classification} risk."

        return RiskOutput(
            default_probability=default_probability,
            risk_classification=risk_classification,
            contributing_factors=contributing_factors,
            explanation=explanation,
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
