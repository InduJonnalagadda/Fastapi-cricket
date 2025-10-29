from fastapi import FastAPI, HTTPException
import os
import requests
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="Cricket Matches API")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"  # Correct endpoint

@app.get("/")
def root():
    return {"message": "Welcome to the Cricket Matches API! Visit /upcoming-matches to see upcoming matches."}

@app.get("/upcoming-matches")
def get_upcoming_matches():
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    data = {
        "model": "llama-3.1-8b-instant",
      # Replace with your Groq model
      #"model": "groq/llama3-70b-8192",
        "messages": [
            {"role": "user", "content": "Provide a list of upcoming international cricket matches with date, teams, and venue."}
        ]
    }
    
    try:
        response = requests.post(GROQ_API_URL, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        matches = result.get("choices", [{}])[0].get("message", {}).get("content", "")
        if not matches:
            raise HTTPException(status_code=502, detail="LLM returned empty response")
        return {"matches": matches}
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error contacting LLM: {e}")
