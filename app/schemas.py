from pydantic import BaseModel, ConfigDict, Field
from typing import Literal

class NoteRequest(BaseModel):
    note: str=Field(min_length = 1, max_length = 10000)
    model_config = ConfigDict(str_strip_whitespace=True, extra="forbid")

class NoteAnalysis(BaseModel):
    summary: str 
    topics: list[str]
    action_items: list[str]
    sentiment: Literal["positive", "negative", "neutral"]

    model_config = ConfigDict(extra="forbid")


