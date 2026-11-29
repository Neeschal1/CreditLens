"""Stage 3: Train machine learning models for credit risk assessment."""
import pandas as pd
import numpy as np
import os
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score, confusion_matrix
import joblib

# Load dataset
data_path = os.path.join(os.path.dirname(__file__), '..', 'requirements', 'credit_data.csv')
df = pd.read_csv(data_path)

# Preprocessing
X = df.drop('default', axis=1)
y = df['default']

# Encode categorical feature
le = LabelEncoder()
X['credit_history_encoded'] = le.fit_transform(X['credit_history'])

# Drop original categorical column
X = X.drop('credit_history', axis=1)

# Feature columns
feature_cols = ['age', 'monthly_income', 'loan_amount', 'existing_debt', 
                'employment_years', 'loan_duration', 'credit_history_encoded']

X = X[feature_cols]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train Logistic Regression
lr = LogisticRegression(random_state=42, max_iter=1000)
lr.fit(X_train_scaled, y_train)
lr_score = lr.score(X_test_scaled, y_test)

# Train Random Forest
rf = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
rf.fit(X_train, y_train)
rf_score = rf.score(X_test, y_test)

# Evaluate models
print("=== Model Evaluation ===")
print("\n--- Logistic Regression ---")
print(f"Accuracy: {lr_score:.4f}")
y_pred_lr = lr.predict(X_test_scaled)
print("Classification Report:")
print(classification_report(y_test, y_pred_lr, target_names=['Non-Default', 'Default']))
try:
    print(f"ROC-AUC: {roc_auc_score(y_test, lr.predict_proba(X_test_scaled)[:, 1]):.4f}")
except:
    pass

print("\n--- Random Forest ---")
print(f"Accuracy: {rf_score:.4f}")
y_pred_rf = rf.predict(X_test)
print("Classification Report:")
print(classification_report(y_test, y_pred_rf, target_names=['Non-Default', 'Default']))
try:
    print(f"ROC-AUC: {roc_auc_score(y_test, rf.predict_proba(X_test)[:, 1]):.4f}")
except:
    pass

# Feature importance from Random Forest
print("\n=== Feature Importance (Random Forest) ===")
importances = rf.feature_importances_
feature_names = feature_cols
for name, imp in sorted(zip(feature_names, importances), key=lambda x: x[1], reverse=True):
    print(f"  {name}: {imp:.4f}")

# Save model and scaler
model_path = os.path.join(os.path.dirname(__file__), '..', 'app', 'credit_model.pkl')
scaler_path = os.path.join(os.path.dirname(__file__), '..', 'app', 'scaler.pkl')
joblib.dump(rf, model_path)
joblib.dump(scaler, scaler_path)
print(f"\nModel saved to {model_path}")
print(f"Scaler saved to {scaler_path}")

# Save feature columns for frontend
cols_path = os.path.join(os.path.dirname(__file__), '..', 'app', 'feature_cols.json')
import json
with open(cols_path, 'w') as f:
    json.dump(feature_cols, f)
print(f"Feature columns saved to {cols_path}")