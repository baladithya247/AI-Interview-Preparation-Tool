# AI Interview Preparation Tool

An AI-powered interview preparation application built using FastAPI, Streamlit, and Groq LLM.

## Features

- Generate technical interview questions
- Model answers for preparation
- Coding challenges
- HR interview questions
- AI-powered mock interview feedback

## Tech Stack

- Python
- FastAPI
- Streamlit
- Groq API
- Llama 3.1

## Project Structure

```text
AI-Interview-Preparation-Tool/
│
├── backend/
│   └── main.py
│
├── frontend/
│   └── app.py
│
├── .env.example
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/AI-Interview-Preparation-Tool.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Environment File

```env
GROQ_API_KEY=your_api_key
```

### Start Backend

```bash
uvicorn backend.main:app --reload
```

### Start Frontend

```bash
streamlit run frontend/app.py
```

## API Endpoints

### Generate Questions

POST

```text
/generate
```

### Mock Interview

POST

```text
/mock_interview
```

## Screenshots

Add screenshots here.

## Future Improvements

- Resume analysis
- Voice interview simulation
- PDF report generation
- Interview scoring dashboard

## Author

Baladithya