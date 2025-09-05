import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

# Sample data
data = {
    'tenure': [1, 24, 12, 36, 5, 72, 2],
    'monthly_charges': [29.85, 56.95, 53.85, 42.30, 70.70, 99.65, 89.10],
    'contract': ['month-to-month', 'one year', 'month-to-month', 'two year', 'month-to-month', 'two year', 'one year'],
    'churn': ['yes', 'no', 'yes', 'no', 'yes', 'no', 'no']
}

df = pd.DataFrame(data)

# Encode categorical values
le = LabelEncoder()
df['contract'] = le.fit_transform(df['contract'])  # month-to-month: 0, one year: 1, two year: 2
df['churn'] = df['churn'].map({'yes': 1, 'no': 0})

# Features and target
X = df[['tenure', 'monthly_charges', 'contract']]
y = df['churn']

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model and label encoder
joblib.dump(model, 'churn_model.pkl')
joblib.dump(le, 'contract_encoder.pkl')

print("Model and encoder saved.")
