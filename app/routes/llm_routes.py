from fastapi import APIRouter
from app.models.request_models import TextRequest, ChatRequest
from app.services.llm_service import generate_response, summarize_text, chat_response

router = APIRouter()

@router.post("/generate")
def generate(req: TextRequest):
    result = generate_response(req.text)
    return {"response": result}

@router.post("/summarize")
def summarize(req: TextRequest):
    result = summarize_text(req.text)
    return {"summary": result}

@router.post("/chat")
def chat(req: ChatRequest):
    result = chat_response(req.message)
    return {"reply": result}