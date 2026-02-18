from langchain_core.runnables import RunnableSerializable
from parsers.ImprovementResult import ImprovementResultSchema
from prompts.Improvement_prompt import get_improvement_prompt
from models.llm import get_model


def build_improvement_chain(model_name:str)->RunnableSerializable:

    model=get_model(model_name)

    structured_model=model.with_structured_output(ImprovementResultSchema)

    improvement_prompt=get_improvement_prompt()

    improvement_chain=improvement_prompt | structured_model

    return improvement_chain

