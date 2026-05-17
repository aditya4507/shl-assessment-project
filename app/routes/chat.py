from fastapi import APIRouter
from app.models.schemas import ChatRequest
from app.services.recommender import generate_response

router = APIRouter()

@router.post("/chat")
def chat(req: ChatRequest):
    return generate_response(req.messages)