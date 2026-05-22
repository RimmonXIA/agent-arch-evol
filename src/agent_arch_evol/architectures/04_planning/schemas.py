from typing import List

from pydantic import BaseModel, Field


class Plan(BaseModel):
    steps: List[str] = Field(description="Ordered list of atomic steps.")
