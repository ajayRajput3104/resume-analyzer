from pydantic import BaseModel
from typing import List



class MatchResultSchema(BaseModel):
    match_score:float
    missing_skills:List[str]   #shortcomings
    strong_skills:List[str]    #skills that are present in resume and job description 
    experience_gap:str         # if any
    improvement_recommendations:List[str]