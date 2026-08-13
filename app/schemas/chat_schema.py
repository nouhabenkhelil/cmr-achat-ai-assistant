from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=1000,
        description="Question utilisateur a traiter par l'assistant Achats.",
    )
    mapping: dict[str, str] | None = None
    sheet_name: str | None = None


class ChatResponse(BaseModel):
    answer: str
    source: str = "chat_without_llm"
    confidence: str = "low"
    selected_tool: str | None = None
    requires_mapping: bool = False
    error: str | None = None
    backend_status: str = "operational"
    data_status: str = "waiting_for_excel_file"
