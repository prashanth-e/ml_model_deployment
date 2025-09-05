import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

# Load dataset
df = pd.read_csv("disease_predictor.csv")

# Encode labels
le = LabelEncoder()
df["disease"] = le.fit_transform(df["disease"])

# Save label encoder for API use
joblib.dump(le, "label_encoder.pkl")

# Split into X and y
X = df.drop("disease", axis=1)
y = df["disease"]

# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "disease_model_v1.pkl")
