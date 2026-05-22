from typing import Optional

from pydantic import BaseModel, Field


class MetacognitiveAnalysis(BaseModel):
    confidence: float = Field(ge=0, le=1)
    strategy: str = Field(description="reason_directly | use_tool | escalate")
    reasoning: str
    tool_to_use: Optional[str] = None
