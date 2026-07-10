from fastapi import APIRouter

from app.application.chat_service import ChatService
from app.schemas.chat import ChatRequest, ChatResponse

router = APIRouter()

chat_service = ChatService()


@router.post(
    "/chat",
    response_model=ChatResponse,
)
async def chat(
    request: ChatRequest,
):
    response = await chat_service.chat(
        request.message,
    )

    return ChatResponse(
        response=response,
    )