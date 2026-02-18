from pydantic import BaseModel
from typing import List



class ResumeSchema(BaseModel):
    name:str
    email:str
    phone:str
    education:List[str]
    skills:List[str]
    projects:List[str]
    experience_years:float 