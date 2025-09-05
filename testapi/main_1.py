from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# Load model
model = joblib.load("breast_cancer_model.pkl")

# Define input schema
class BreastCancerInput(BaseModel):
    features: list[float]  # 30 features required
    {
  "features": [
    17.99, 10.38, 122.8, 1001.0, 0.1184,
    0.2776, 0.3001, 0.1471, 0.2419, 0.07871,
    1.095, 0.9053, 8.589, 153.4, 0.006399,
    0.04904, 0.05373, 0.01587, 0.03003, 0.006193,
    25.38, 17.33, 184.6, 2019.0, 0.1622,
    0.6656, 0.7119, 0.2654, 0.4601, 0.1189
  ]
}

app = FastAPI(title="Breast Cancer Classifier")

@app.get("/")
def read_root():
    return {"message": "Breast Cancer Prediction API"}

@app.post("/predict")
def predict(data: BreastCancerInput):
    features = np.array(data.features).reshape(1, -1)
    prediction = model.predict(features)
    result = "Malignant" if prediction[0] == 0 else "Benign"
    return {"prediction": result}
