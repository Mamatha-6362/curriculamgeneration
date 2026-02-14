from pydantic import BaseModel
from typing import List, Optional

class CourseRequest(BaseModel):
    topic: str
    level: str  # e.g., Beginner, Intermediate, Advanced
    duration: str # e.g., 4 weeks, 10 hours
    additional_context: Optional[str] = None

class TopicRequest(BaseModel):
    domain: str
    level: str

class OutcomeRequest(BaseModel):
    description: str

class Topic(BaseModel):
    title: str
    description: str
    duration: str

class Module(BaseModel):
    title: str
    topics: List[Topic]

class CourseStructure(BaseModel):
    title: str
    description: str
    modules: List[Module]
    learning_outcomes: List[str]

class TopicRecommendation(BaseModel):
    topics: List[str]

class LearningOutcomes(BaseModel):
    outcomes: List[str]
