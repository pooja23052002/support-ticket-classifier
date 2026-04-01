from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from google import genai

app = FastAPI(title="Support Ticket Classifier")

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY missing in Cloud Run")

client = genai.Client(api_key=api_key)

class TicketRequest(BaseModel):
    text: str

@app.get("/")
def health():
    return {"status": "running"}

@app.post("/classify")
async def classify_ticket(request: TicketRequest):
    try:
        prompt = f"""
Classify this support ticket into exactly one priority:
High, Medium, or Low

Ticket: {request.text}

Rules:
- High = outage / production down / all users
- Medium = login / access / one user
- Low = UI help / how-to / feature request

Return one word only.
"""
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return {"priority": response.text.strip()}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        