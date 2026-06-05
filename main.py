from fastapi import FastAPI
from groq import Groq
from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

class PromptRequest(BaseModel):
    role: str

class ChatRequest(BaseModel):
    role: str
    message: str

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

@app.get("/")
def home():
    return {"message": "AI Interview Prep API Running"}

@app.post("/generate")
def generate_questions(data: PromptRequest):

    prompt = f"""
    You are an expert technical interviewer.

    Generate interview preparation content for the role: {data.role}

    Include:
    1. 5 Technical Interview Questions
    2. Model Answers
    3. 3 Coding Problems
    4. 3 HR Questions
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return {"response": response.choices[0].message.content}

@app.post("/mock_interview")
def mock_interview(data: ChatRequest):

    prompt = f"""
    Conduct a mock interview for a {data.role} position.

    Candidate answer: {data.message}

    Evaluate the answer and give feedback.
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return {"response": response.choices[0].message.content}