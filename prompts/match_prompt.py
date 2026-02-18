from langchain_core.prompts import ChatPromptTemplate


def get_match_prompt():

    match_prompt = ChatPromptTemplate.from_template("""
        You are an ATS (Applicant Tracking System).

        Compare the resume with the job description.

        Resume (JSON):
        {resume_json}

        Job Description:
        {job_description}

        Guidelines:
        - Give match_score between 0 and 100.
        - Be strict.
        - Identify missing hard skills.
        - Do not hallucinate.
        """)

    return match_prompt
