from langchain_core.prompts import ChatPromptTemplate


def get_extraction_prompt():

    extraction_prompt = ChatPromptTemplate.from_template("""
    You are expert resume parser.
    Extract structured information from the resume:
    resume:
    {resume_text}
    """)

    return extraction_prompt
