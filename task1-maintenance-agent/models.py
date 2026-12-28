from typing import Literal

from pydantic import BaseModel


class Classification(BaseModel):
    """What the LLM is allowed to return."""
    category: Literal["Electrical", "Mechanical", "Sensor", "Unknown"]
    priority: Literal["Low", "Medium", "High"]
    reason: str


class ComplaintRecord(Classification):
    complaint: str
