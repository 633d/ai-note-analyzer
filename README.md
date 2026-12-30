# AI Note Analyzer

An AI-powered REST API built with **FastAPI, Pydantic v2, and Google Gemini**. It accepts raw notes and returns structured analysis in JSON.

## Features

- REST API built with FastAPI.
- Request validation using Pydantic.
- Gemini-powered note analysis with structured JSON output.
- Summary, topic extraction, action items, and sentiment classification.
- Asynchronous Gemini API integration.
- Latency measurement and logging.
- Error handling for AI service failures.
- Docker containerization.
- Automated API and schema tests.

## Tech Stack

- Python 3.13
- FastAPI
- Pydantic v2
- Google GenAI SDK
- Uvicorn
- Pytest
- Docker

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Health check |
| POST | `/analyze-note` | Analyze a note using Gemini |

### Example Request

`POST /analyze-note`

```json
{
  "note": "Complete the backend API by Friday. Review database concepts and prepare for the technical interview."
}
```

### Example Response

```json
{
  "summary": "The note outlines backend development and interview preparation tasks.",
  "topics": ["Backend Development", "Database Concepts", "Interview Preparation"],
  "action_items": [
    "Complete the backend API by Friday",
    "Review database concepts",
    "Prepare for the technical interview"
  ],
  "sentiment": "neutral"
}
```

## Local Setup

Clone the repository:

```bash
git clone https://github.com/633d/ai-note-analyzer.git
cd ai-note-analyzer
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Start the server:

```bash
uvicorn app.main:app --reload
```

Open the interactive API documentation:

`http://localhost:8000/docs`

## Docker

Build the image:

```bash
docker build -t ai-note-analyzer .
```

Run the container:

```bash
docker run --rm -p 8000:8000 --env-file .env ai-note-analyzer
```

## Run Tests

```bash
python -m pytest -v
```

## Current Scope

This version provides stateless AI-powered note analysis. Persistent storage, vector embeddings, and semantic retrieval are planned for the next development milestone.

## Author

[633d](https://github.com/633d)
