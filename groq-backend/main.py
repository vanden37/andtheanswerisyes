from fastapi import FastAPI
from pydantic import BaseModel
import os
import requests
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

app = FastAPI()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {"status": "ok", "message": "Groq backend running"}


@app.post("/chat")
def chat(req: ChatRequest):
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "user", "content": req.message}
            ],
        },
    )

    data = response.json()

    # 🔥 DEBUG (very important)
    if "choices" not in data:
        return {
            "error": True,
            "groq_response": data
        }

    return {
        "reply": data["choices"][0]["message"]["content"]
    }


@app.post("/version")
def version(req: ChatRequest):
    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json",
        },
        json={
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "user", "content": req.message}
            ],
        },
    )

    data = response.json()

    print("GROQ STATUS:", response.status_code)
    print("GROQ RESPONSE:", data)

    return data
