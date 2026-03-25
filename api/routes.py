from fastapi import APIRouter
from services.ai_services import get_ai_response

router = APIRouter()

@router.get("/")
def home():
    return {"message": "Backend running successfully"}

# ✅ ADD THIS
@router.post("/chat")
def chat(message: str):
    response = get_ai_response(message)
    return {"response": response}