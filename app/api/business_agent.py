from fastapi import APIRouter

from app.services.business_agent_service import BusinessAgentService
print("========== BUSINESS AGENT ROUTER LOADED ==========")
router = APIRouter(
    prefix="/agent",
    tags=["AI Agent"],
)

service = BusinessAgentService()


@router.post("/analyze")
def analyze(question: str):
    return service.analyze_question(question)
