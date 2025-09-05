from fastapi import FastAPI, Request
from pydantic import BaseModel
from typing import Optional
import os

# For OpenAI API
import openai

# For local LLM (optional)
from transformers import pipeline

# Choose LLM provider
USE_OPENAI = False  # Set to False to use local model

if USE_OPENAI:
    openai.api_key = os.getenv("OPENAI_API_KEY")
else:
    # Load a local model (adjust model as needed)
    local_model = pipeline("text-generation", model="gpt2")

app = FastAPI(title="LLM Agent API")

class Query(BaseModel):
    prompt: str
    temperature: Optional[float] = 0.7
    max_tokens: Optional[int] = 150


@app.post("/ask")
async def ask(query: Query):
    if USE_OPENAI:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # or gpt-4 if you have access
            messages=[
                {"role": "system", "content": "You are a helpful AI agent."},
                {"role": "user", "content": query.prompt}
            ],
            temperature=query.temperature,
            max_tokens=query.max_tokens
        )
        answer = response['choices'][0]['message']['content'].strip()
    else:
        output = local_model(query.prompt, max_length=query.max_tokens)[0]['generated_text']
        answer = output.strip()

    return {"response": answer}
