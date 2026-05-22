from pydantic import BaseModel, Field


class VerificationResult(BaseModel):
    is_successful: bool = Field(description="True if observation answers the sub-question.")
    reasoning: str = Field(description="Reasoning for the verification decision.")
