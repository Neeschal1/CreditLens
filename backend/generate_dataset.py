"""Stage 1: Generate synthetic borrower dataset for CreditLens."""
import numpy as np
import pandas as pd
import os

np.random.seed(42)

n_samples = 2500

# Generate realistic synthetic data
age = np.random.normal(35, 10, n_samples)
age = np.clip(age, 18, 70).astype(int)

monthly_income = np.random.normal(50000, 20000, n_samples)
monthly_income = np.clip(monthly_income, 15000, 200000).astype(int)

loan_amount = np.random.uniform(100000, 1000000, n_samples)
loan_amount = np.clip(loan_amount, 100000, 1000000).astype(int)

existing_debt = np.random.uniform(0, 500000, n_samples)
existing_debt = np.clip(existing_debt, 0, 500000).astype(int)

employment_years = np.random.exponential(5, n_samples)
employment_years = np.clip(employment_years, 0.5, 30).astype(int)

# Credit history: Good, Fair, Bad
credit_history_options = ['Good', 'Fair', 'Bad']
credit_history = np.random.choice(credit_history_options, n_samples, p=[0.5, 0.3, 0.2])

# Loan duration in months
loan_duration = np.random.choice([12, 24, 36, 48, 60], n_samples, p=[0.1, 0.3, 0.3, 0.2, 0.1])

# Debt-to-income ratio
dt_ratio = existing_debt / (monthly_income + 1)

# Default probability based on financial factors
# Higher loan amount, lower income, higher debt, shorter employment, worse credit history -> higher default
default_prob = (
    0.15  # base rate
    + (loan_amount / 1000000) * 0.05
    - (monthly_income / 100000) * 0.03
    + (existing_debt / 500000) * 0.1
    - (employment_years / 30) * 0.04
)

# Convert credit history to numerical impact
credit_map = {'Good': -0.1, 'Fair': 0.0, 'Bad': 0.2}
default_prob += np.array([credit_map[c] for c in credit_history])

# Normalize default probability to 0-1 range
default_prob = np.clip(default_prob, 0, 1)

# Binary default label
default_label = (np.random.random(n_samples) < default_prob).astype(int)

# Create DataFrame
df = pd.DataFrame({
    'age': age,
    'monthly_income': monthly_income,
    'loan_amount': loan_amount,
    'existing_debt': existing_debt,
    'employment_years': employment_years,
    'credit_history': credit_history,
    'loan_duration': loan_duration,
    'default': default_label
})

# Save to CSV
output_path = os.path.join(os.path.dirname(__file__), '..', 'requirements', 'credit_data.csv')
df.to_csv(output_path, index=True)
print(f"Dataset generated: {len(df)} records saved to {output_path}")
print(df.head())
print(f"\nDefault distribution: {df['default'].value_counts().to_dict()}")