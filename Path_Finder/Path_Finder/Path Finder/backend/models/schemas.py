from pydantic import BaseModel, Field
from typing import Dict


class LearnerProfile(BaseModel):
    career: str
    skills: Dict[str, int] = Field(default_factory=dict)
    experience: str = "Beginner"
    hours_per_week: int = 10
class AssessmentSubmission(BaseModel):
    career: str
    skill: str
    score: int = Field(ge=0, le=100)
    skills: Dict[str, int] = Field(default_factory=dict)
    experience: str = "Beginner"
    hours_per_week: int = 10