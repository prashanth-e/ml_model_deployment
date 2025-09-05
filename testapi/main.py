from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np
import joblib
model = joblib.load('disease_model.pkl')


app = FastAPI()

class SymptomInput(BaseModel):
    fever : int
    cough : int
    fatigue : int
@app.get('/')
def root ():
    return {"message": "Disease Prediction Static API"}

@app.post('/predict_disease')
def predict_disease(symptoms: SymptomInput):
    features = np.array([[symptoms.fever,symptoms.cough,symptoms.fatigue]])
    prediction = model.predict(features)
    print(prediction)
    return {'predicted_disease': prediction[0]}