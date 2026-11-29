# CreditLens - Intelligent Credit Risk Assessment System

## Project Overview
CreditLens is a machine learning-based application that evaluates a borrower's financial profile and estimates the probability that they might default on a loan. The system analyzes key financial factors including income stability, existing debt levels, employment history, and credit history to provide a comprehensive credit risk assessment.

## Problem Solved
Financial institutions receive numerous loan applications manually evaluating every applicant can be time-consuming and inconsistent. CreditLens automates the initial borrower risk evaluation using a trained machine learning model, providing consistent criteria and explanations for risk classifications.

## How the Data Was Built
1. **Synthetic Dataset Generation**: Generated 2,500 realistic borrower records using Python with credible financial relationships between features:
   - Age, Monthly Income, Loan Amount, Existing Debt
   - Employment Years, Credit History (Good/Fair/Bad), Loan Duration
   - Default labels assigned based on financial factor relationships (debt-to-income, credit history impact, employment stability)

2. **Feature Engineering**: Created meaningful relationships between income, debt, repayment capacity and default labels. The dataset reflects realistic financial scenarios where higher debt relative to income, lower income, and poorer credit history increase default probability.

3. **Model Training**: Trained two models using Scikit-learn:
   - **Logistic Regression**: Baseline model (≈81.8% accuracy)
   - **Random Forest Classifier**: Comparison model with feature importance analysis
   
   Models evaluated using accuracy, precision, recall, F1-score, and ROC-AUC. Feature importance analysis revealed: existing_debt > loan_amount > monthly_income > age > credit_history > employment_years > loan_duration.

## Project Structure
```
CreditLens/
├── requirements/         # Project requirements and draft files
├── backend/             # FastAPI backend + ML models
│   ├── generate_dataset.py  # Generate synthetic data
│   ├── train_model.py       # Train ML models
│   └── app.py              # FastAPI prediction endpoint
├── app/                 # ReactJS frontend
├── .env                 # Environment variables (API keys)
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

## Model Performance
- **Random Forest**: ≈74.6% accuracy, 0.6220 ROC-AUC
- **Logistic Regression**: ≈81.8% accuracy, 0.6651 ROC-AUC
- Key contributing factors: existing_debt, loan_amount, monthly_income

## How to Run the Project

### Prerequisites
- Python 3.13+
- Git

### Backend (FastAPI)
1. Navigate to the backend directory:
   ```bash
   cd CreditLens/backend
   ```
2. Install dependencies:
   ```bash
   pip install fastapi uvicorn pandas numpy scikit-learn shap matplotlib seaborn
   ```
3. Start the server:
   ```bash
   python -m uvicorn app:app --port 8000
   ```
   - Server runs at: `http://127.0.0.1:8000`
   - API endpoint: `POST /predict`

## API Example
```bash
curl -X POST "http://127.0.0.1:8001/predict" \
  -H "Content-Type: application/json" \
  -d '{"age":35,"monthly_income":65000,"loan_amount":500000,"existing_debt":150000,"employment_years":3,"credit_history":"Fair","loan_duration":24}'
```

## Output
```json
{
  "default_probability": 0.17,
  "risk_classification": "Low",
  "contributing_factors": ["Existing debt is high relative to income", "Loan amount is high relative to income"],
  "explanation": "Based on your financial profile, the predicted default probability is 17.0%. Key factors: Existing debt is high relative to income; Loan amount is high relative to income. Your risk classification is Low risk."
}
```

## Notes
- The backend uses a trained Random Forest model with joblib persistence
- The frontend connects to the FastAPI backend via HTTP requests
- Synthetic dataset generated for demonstration purposes (not real historical data)
- Environment variables for API keys are configured in `.env` file
- The `requirements/` folder is gitignored for GitHub deployment