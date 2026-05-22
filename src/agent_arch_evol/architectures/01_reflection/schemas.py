"""Pydantic state models for Reflection."""

from typing import List

from pydantic import BaseModel, Field


class DraftCode(BaseModel):
    code: str = Field(description="Python code to solve the user's request.")
    explanation: str = Field(description="A brief explanation of how the code works.")


class Critique(BaseModel):
    has_errors: bool
    is_efficient: bool
    suggested_improvements: List[str]
    critique_summary: str


class RefinedCode(BaseModel):
    refined_code: str
    refinement_summary: str
