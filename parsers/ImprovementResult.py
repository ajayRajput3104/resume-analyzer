from pydantic import BaseModel
from typing import List



class ImprovementResultSchema(BaseModel):
    rewritten_experience_points: List[str]
    skill_additions: List[str]
    ats_optimization_tips: List[str]
    quantified_rewrite_examples: List[str]
    overall_resume_feedback: str