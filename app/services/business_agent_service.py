from typing import Any

from app.schemas.business_tool_schema import BusinessDomain
from app.services.business_capability_service import BusinessCapabilityService
from app.services.tool_router import business_tool_router
from app.services.tool_selection_service import ToolSelectionService


class BusinessAgentService:
    def __init__(self):
        self.capability_service = BusinessCapabilityService()
        self.selector = ToolSelectionService()

    def analyze_question(self, question: str) -> dict[str, Any]:
        capabilities = self.capability_service.get_available_capabilities()

        return {
            "question": question,
            "available_capabilities": capabilities,
            "status": "ready_for_tool_selection",
        }

    def execute_question(self, question: str, dataframe):
        selected = self.selector.select_tool(question)

        result = business_tool_router.execute(
            domain=selected["domain"],
            tool_name=selected["tool_name"],
            dataframe=dataframe,
        )

        return {
            "question": question,
            "selected_tool": selected,
            "result": result,
        }
