from pydantic import BaseModel, Field
from typing import Literal

class ProposalCreate(BaseModel):
    instruction: str = Field(min_length=5, max_length=3000)

class ProposalDecision(BaseModel):
    decision: Literal["APPROVE"]
    approval_note: str = Field(default="", max_length=1000)

class ProposalRejection(BaseModel):
    reason: str = Field(default="", max_length=1000)
