from typing import List, Dict, Optional, Literal
from pydantic import BaseModel, Field
from langgraph.graph import MessagesState
from langchain_core.messages import BaseMessage

class UserStory(BaseModel):
    id: int
    title: str
    role: str
    goal: str
    benefit: str
    acceptance_criteria: str
    story_points: Optional[str] = None
    priority: Optional[str] = None
    epic: Optional[str] = None
    components: List[str] =[]
    labels: List[str] =[]