from fastapi import FastAPI, Depends, status, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np

from . schemas import schemas

from .utils import auth

from .routers import login
# Load model and label encoder
model = joblib.load("disease_model_v1.pkl")
label_encoder = joblib.load("label_encoder.pkl")



app = FastAPI(title="Disease Predictor API")

app.include_router (login.router)
@app.get("/")
def home():
    return {"message": "Welcome to the Disease Predictor API"}

@app.post("/predict")
def predict_disease(data: schemas.DiseaseInput , username: str = Depends(login.get_current_user)):
    features = np.array([[data.fever, data.cough, data.fatigue, data.headache, data.age]])
    prediction = model.predict(features)
    predicted_label = label_encoder.inverse_transform(prediction)[0]
    return {"predicted_disease": predicted_label, "predicted_for": username}

    # return {"predicted_disease": predicted_label}


