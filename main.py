from chains.extraction_chain import build_extraction_chain
from chains.match_chain import build_match_chain
from chains.improvement_chain import build_improvement_chain
from loaders.resume_loader import ResumeLoader
from dotenv import load_dotenv
from pprint import pprint

load_dotenv()


def main():
    print("Hello from resume-analyzer!")

    #load the resume
    file_path = (
        r"C:\Users\arajput\Documents\LEARNINGS\Resume-Analyzer\Ajay_Rajput_Resume.pdf"
    )

    loader = ResumeLoader(file_path)

    resume_text = loader.load()

    #extract structured info
    extraction_chain = build_extraction_chain("llama-3.3-70b-versatile")

    extraction_result = extraction_chain.invoke({"resume_text": resume_text})

    resume_json = extraction_result.model_dump_json()
    pprint(f"Resume JSON Dict:{resume_json}")

    #match resume with job description

    job_description = """
        We are hiring a Backend Engineer with:
        - 3+ years Python experience
        - Expert-level Python with FastAPI or Django.
        - Hands-on AWS (Lambda, S3, RDS) and Docker/Kubernetes.
        - Experience building Microservices and RESTful APIs.
        - Strong PostgreSQL (query optimization) and Redis (caching).
        """
    #extract structured info
    match_chain = build_match_chain("llama-3.3-70b-versatile")

    match_result = match_chain.invoke({"resume_json":resume_json,"job_description":job_description})

    match_result_json = match_result.model_dump_json()
    pprint(f"Match Result JSON:{match_result_json}")
    
    #Improvement:to make resume better for the given job description

    improvement_chain = build_improvement_chain("llama-3.3-70b-versatile")  

    improvement_result= improvement_chain.invoke({"resume_json":resume_json,"job_description":job_description,"match_result_json":match_result_json})

    improvement_result_json=improvement_result.model_dump_json()
    pprint(f"Improvement Result JSON:{improvement_result_json}")    

if __name__ == "__main__":
    main()
