import os
import requests
from fastapi import FastAPI
from fastapi.responses import Response

app = FastAPI()

API_A_URL = os.getenv("API_A_URL", "http://api-a")

@app.get("/")
def root():

    try:
        r = requests.get(API_A_URL, timeout=2)
        r.raise_for_status()
        data = r.json()
    except Exception as e:
        data = {"error": str(e)}

    return {
        "service": "B",
        "calls": API_A_URL,
        "response_from_a": data
    }

@app.get("/health")
def health():
    return {"status": "ok"}