from langchain_groq import ChatGroq


def get_model(model_name: str) -> ChatGroq:
    model = ChatGroq(
        model=model_name,  # "",
        temperature=0,
    )
    return model
