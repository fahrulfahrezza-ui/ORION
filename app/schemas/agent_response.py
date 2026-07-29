from pydantic import BaseModel
from typing import Optional


class AgentData(BaseModel):
    key: Optional[str] = None
    value: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None
    title: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None


class AgentResponse(BaseModel):
    intent: str
    response: str
    data: AgentData