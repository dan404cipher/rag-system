from fastapi import APIRouter

from app.models.schemas import AskRequest, AskResponse
from app.services.rag_service import ask_question

router = APIRouter()

@router.post("/ask", response_model = AskResponse)


async def ask(request: AskRequest):
    """Ask Rag a question"""
    answer =  ask_question(request.question)
    return AskResponse(answer = answer)
    

   
    

