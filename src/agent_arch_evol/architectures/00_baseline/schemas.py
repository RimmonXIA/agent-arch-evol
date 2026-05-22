"""Baseline has no structured intermediate state."""

from pydantic import BaseModel, Field


class BaselineOutput(BaseModel):
    text: str = Field(description="Single-shot model response.")
