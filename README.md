# andtheanswerisyes
simple web interface to use llm

## Goal
Build a simple web interface that uses Groq LLM API.

---

## Setup Steps

### 1. Setup project structure
my-llm-app/

  backend/
    .venv/
    main.py
    .env

  frontend/

### 1. Install dependencies
python -m venv .answer-llm
python -m pip install fastapi uvicorn requests python-dotenv

### 2. Create GROQ API key
https://console.groq.com/keys

create .env file inside your groq-backend folder and specify this in the file
GROQ_API_KEY=your_key_here

### 3. Create main.py

### 4. Run server
uvicorn main:app --reload --port 3001

### 5. Test it with 
cmd Invoke-RestMethod -Uri "http://127.0.0.1:3001/chat" -Method Post -ContentType "application/json" -Body '{"message":"Explain AI in simple terms using french"}'

bash curl -X POST http://127.0.0.1:3001/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"message\":\"Explain AI in simple terms\"}"

## Go Docker

### 1. Initial steps

create requirements.txt

create Dockerfile

docker build -t groq-backend .

docker run -p 8000:8000 groq-backend
