from google import genai
from app.config import settings
from app.schemas import NoteAnalysis
import logging
import time

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

MODEL = "gemini-3.8-flash"
client = genai.Client(api_key=settings.gemini_api_key)

class GeminiServiceError(Exception):
    pass

async def analyze_note(note: str):
    prompt = (
        f"Analyze the following note: {note}\n"
        "Produce:\n"
        "1. A concise summary.\n"
        "2. Relevant topics.\n"
        "3. Action items.\n"
        "4. Sentiment: exactly one of positive, negative, or neutral.\n"
        "Do not invent information that is not present in the note."
    )

    try:
        start_time = time.perf_counter()
        response = await client.aio.interactions.create(
            model=MODEL,
            input=prompt,
            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": NoteAnalysis.model_json_schema(),
            },
        )
        end_time = time.perf_counter()
    except Exception as exc:
        logger.exception("Gemini API request failed")
        raise GeminiServiceError(
            "Gemini service is temporarily unavailable."
        ) from exc

    latency_ms = (end_time - start_time) * 1000
    logger.info(f"Gemini analysis completed in {latency_ms:.2f} ms")

    result = NoteAnalysis.model_validate_json(response.output_text)
    return result