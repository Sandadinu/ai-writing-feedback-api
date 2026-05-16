from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TextInput(BaseModel):
    text: str


@app.post("/analyze")
def analyze_text(data: TextInput):

    return {
        "original_text": data.text,
        "corrected_version": "I went to school yesterday and I learned English well.",
        "clarity_score": 72,
        "feedback": "Grammar and tense issues detected."
    }