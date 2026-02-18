from models.llm import get_model
from prompts.match_prompt import get_match_prompt
from parsers.MatchResultSchema import MatchResultSchema
from langchain_core.runnables import RunnableSerializable


def build_match_chain(model_name: str) -> RunnableSerializable:
    model = get_model(model_name)
    structured_model = model.with_structured_output(MatchResultSchema)

    match_prompt = get_match_prompt()

    match_chain = match_prompt | structured_model

    return match_chain
