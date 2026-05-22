"""Pydantic state models for Episodic + Semantic Memory. See DEMO_ConceptsToLearn.md."""

from pydantic import BaseModel, Field


class PlaceholderState(BaseModel):
    """Replace with architecture-specific state fields."""

    message: str = Field(default="", description="User input or trace anchor.")
