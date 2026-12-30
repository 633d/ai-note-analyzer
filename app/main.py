from fastapi import FastAPI, HTTPException
from app.schemas import NoteRequest, NoteAnalysis
from app.services.gemini import analyze_note, GeminiServiceError


app = FastAPI(
    title = "AI Note Analyzer",
    version = "1.0.0",
)

@app.get("/")
def root():
    return {
        "message": "AI Note Analyzer API",
        "status": "running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AI Note Analyzer",
    }

@app.post("/analyze-note", response_model=NoteAnalysis)
async def analyze_note_endpoint(request: NoteRequest):
    try:
        return await analyze_note(request.note)

    except GeminiServiceError:
        raise HTTPException(
            status_code=503,
            detail="AI analysis service is temporarily unavailable. Please try again."
        )