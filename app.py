from fastapi import FastAPI
from pydantic import BaseModel

from translator import TranslatorService


app = FastAPI(
    title="SAP RAP Odia Translator API",
    version="1.0"
)


class TranslationRequest(BaseModel):
    text: str


class TranslationResponse(BaseModel):
    translation: str


@app.get("/")
def home():

    return {
        "message": "SAP RAP Odia Translator API is Running"
    }


@app.post("/translate", response_model=TranslationResponse)
def translate(request: TranslationRequest):

    odia_text = TranslatorService.translate_to_odia(
        request.text
    )

    return TranslationResponse(
        translation=odia_text
    )