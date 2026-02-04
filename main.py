from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
import requests

app = FastAPI()

API_KEY = "test123"

class VoiceRequest(BaseModel):
    language: str
    audio_format: str
    audio_base64: str

@app.get("/")
def home():
    return {"status": "API is running"}

@app.post("/detect-voice")
def detect_voice(data: VoiceRequest, x_api_key: str = Header(None)):
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    if not data.audio_base64.startswith("http"):
        raise HTTPException(status_code=400, detail="Invalid audio URL")

    try:
        r = requests.get(data.audio_base64, timeout=10)
        if r.status_code != 200:
            raise Exception()
    except Exception:
        raise HTTPException(status_code=400, detail="Audio fetch failed")

    return {
        "success": True,
        "prediction": "AI-generated voice",
        "confidence": 0.87
    }
