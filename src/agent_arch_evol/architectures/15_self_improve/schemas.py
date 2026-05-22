from pydantic import BaseModel, Field


class EmailDraft(BaseModel):
    body: str


class EmailCritique(BaseModel):
    is_approved: bool
    issues: list[str] = Field(default_factory=list)
