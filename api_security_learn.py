# app/main.py

from fastapi import FastAPI, Depends, HTTPException
from fastapi.security.api_key import APIKeyHeader
from dotenv import load_dotenv
import os

# Load the API key from the .env file
load_dotenv()
API_KEY = os.getenv("API_KEY")

API_KEY_NAME = "X-API-Key"  # Header name expected from the client

# Create FastAPI app
app = FastAPI(title="Secure ML Model API")

# Create header object
api_key_header = APIKeyHeader(name=API_KEY_NAME, auto_error=False)

# Dependency to check the API key
def verify_api_key(api_key: str = Depends(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API Key")
    return api_key

# Protected route
@app.post("/predict")
def predict(features: list[float], api_key: str = Depends(verify_api_key)):
    # Replace with your real ML model logic
    return {"prediction": "This is a fake prediction for testing"}
