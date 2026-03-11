from pydantic import BaseModel, Field
from typing import List, Optional

class ActionItem(BaseModel):
    description: str
    assignee: Optional[str] = None
    due: Optional[str] = None  # ISO date or free-text
    priority: Optional[str] = None  # e.g. low/medium/high
    context: Optional[str] = None

class ExtractionResult(BaseModel):
    subject: Optional[str] = None
    summary: Optional[str] = None
    action_items: List[ActionItem] = Field(default_factory=list)
    stakeholders: List[str] = Field(default_factory=list)
    deadlines: List[str] = Field(default_factory=list)
    raw_text: Optional[str] = None
    confidence: Optional[float] = None