from fastapi import APIRouter

from app.models.request_models import ChatRequest
from app.models.response_models import ChatResponse

from app.services.router_service import RouterService
from app.llm.manager import LLMManager

router = APIRouter()

router_service = RouterService()
llm_manager = LLMManager()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    selected_model = router_service.classify(request.query)

    answer = llm_manager.generate(
        request.query,
        selected_model
    )

    return ChatResponse(
        response=answer,
        model_used=selected_model,
        tier="dynamic"
    )