from models.llm import get_model
from prompts.extraction_prompt import get_extraction_prompt
from parsers.ResumeSchema import ResumeSchema
from langchain_core.runnables import RunnableSerializable

def build_extraction_chain(model_name:str)->RunnableSerializable:
    model=get_model(model_name)
    structured_model=model.with_structured_output(ResumeSchema)
    
    extraction_prompt=get_extraction_prompt()

    extraction_chain=extraction_prompt | structured_model

    return extraction_chain
