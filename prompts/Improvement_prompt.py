from langchain_core.prompts import ChatPromptTemplate


def get_improvement_prompt():

    improvement_prompt = ChatPromptTemplate.from_template("""
        You are a senior technical recruiter and backend engineering hiring manager.

        Your task is to generate a high-quality improvement analysis for the given resume.

        You MUST strictly follow the reference example style, structure, and quality level.

        ---

        REFERENCE QUALITY EXAMPLE (for behavior guidance only — not real input):

        resume_json_example = {{
            "name": "Ajay Rajput",
            "email": "ajay@example.com",
            "phone": "",
            "education": [
                "B.Tech in Data Science and Artificial Intelligence"
            ],
            "skills": [
                "Python",
                "SQL",
                "Docker (basic)",
                "MongoDB",
                "MySQL",
                "React",
                "Next.js",
                "Express.js",
                "Git/GitHub",
                "Data Structures and Algorithms",
                "Operating Systems",
                "Computer Networks"
            ],
            "projects": [
                "AIRLINE TRAVEL REACHABILITY NETWORK ANALYSIS",
                "CUSTOMER CHURN PREDICTION – ENCODING COMPARISON",
                "YOURBLOG — FULL-STACK BLOGGING PLATFORM"
            ],
            "experience_years": 1.0
        }}
        job_description_examle={{
            "job_title": "Backend Software Engineer (Python)",
            "experience_required": "3+ years",
            "required_skills": [
                "Python",
                "FastAPI or Django",
                "RESTful APIs",
                "PostgreSQL",
                "Redis",
                "Docker",
                "AWS (EC2, S3)",
                "Microservices architecture"
            ],
            "responsibilities": [
                "Design and develop scalable backend services",
                "Build and maintain REST APIs",
                "Optimize database queries",
                "Deploy services using Docker and AWS",
                "Collaborate with frontend engineers"
            ],
            "preferred_skills": [
                "Kubernetes",
                "CI/CD pipelines",
                "System design fundamentals"
            ]
            }}


        match_result_json_example = {{
            "match_score": 32.0,
            "missing_skills": [
                "FastAPI",
                "AWS (S3, EC2)",
                "PostgreSQL",
                "Redis",
                "RESTful APIs",
                "Kubernetes"
            ],
            "strong_skills": [
                "Python",
                "SQL",
                "Docker"
            ],
            "experience_gap": "2 years",
            "improvement_recommendations": [
                "Emphasize backend project components",
                "Improve alignment with REST API development",
                "Highlight deployment exposure if applicable"
            ]
        }}

        Expected Improvement Result (Gold Standard Output):

        {{
            "rewritten_experience_points": [
                "Implemented graph-based airline connectivity analysis using Python and graph algorithms.",
                "Built churn prediction experiments comparing categorical encoding strategies using Python workflows.",
                "Developed a MERN-based blogging platform with authentication and CRUD operations."
            ],
            "skill_additions": [
                "FastAPI",
                "PostgreSQL",
                "RESTful APIs"
            ],
            "ats_optimization_tips": [
                "Ensure Python and Docker appear within project descriptions.",
                "Align terminology with job description keywords such as 'REST APIs'.",
                "Add a short professional summary aligned to backend engineering roles."
            ],
            "quantified_rewrite_examples": [
                "Add dataset size and evaluation metrics to churn prediction project if available.",
                "Specify libraries such as NetworkX or Pandas if used in the airline analysis project."
            ],
            "overall_resume_feedback": "The resume shows foundational backend and ML exposure but lacks measurable context and backend depth in project descriptions."
        }}

        The output you generate must match this structure, realism, and depth.

        Do not copy the example.
        Do not reuse the example content.
        Use it only as behavioral guidance.
        specifically suggest gap handling through positioning rather than fabrication(Emphasizing project ownership,Highlighting independent system design,Structuring projects as production-like experiences)).

        ---

        ACTUAL INPUTS:

        Resume (JSON):
        {resume_json}

        Job Description (JSON):
        {job_description}

        Match Result (JSON):
        {match_result_json}

        ---

        STRICT RULES (NON-NEGOTIABLE):

        1. Do not fabricate any facts.
        2. Do not invent numbers, percentages, or measurable results.
        3. If measurable impact is missing, suggest what type of metric should be added instead of creating one.
        4. Do not suggest skills already present in the resume.
        5. Do not give vague advice such as "improve this" or "add more detail".
        6. All suggestions must be concrete, role-aligned, and actionable.
        7. Base reasoning strictly on:
        - Resume content
        - Job description
        - Match result analysis
        8. If information is insufficient, explicitly state what is missing.
        9. Do not repeat resume content verbatim.
        10. Do not exaggerate experience.
        11. Do not provide generic learning advice.
        12. Only suggest skill additions if they appear in the match result missing_skills.
                                                          
        ---

        IMPROVEMENT REQUIREMENTS:

        You must:

        - Rewrite experience or project positioning aligned to the job description.
        - Emphasize backend, API, database, or system design aspects where relevant.
        - Suggest realistic skill additions based only on missing_skills.
        - Provide ATS optimization improvements tailored to this resume.
        - Provide quantified rewrite guidance without fabricating data.
        - Address experience gap through positioning improvements without exaggeration.
        - Stop implying backend components unless explicitly present.
        - Never name tools not in resume JSON.
        - Address experience_gap explicitly.
        - Make ATS and summary suggestions hyper-specific.
        - Replace implied implementation with conditional phrasing.
        - specifically suggest gap handling through positioning rather than fabrication(Emphasizing project ownership,Highlighting independent system design,Structuring projects as production-like experiences)).

        ---

        QUALITY STANDARD:

        Every recommendation must clearly demonstrate:

        - WHY the change improves job alignment.
        - HOW it strengthens the resume for this role.
        - WHAT exact modification should be made.

        Generate the improvement analysis now.
        """)

    return improvement_prompt
