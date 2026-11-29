import os

from dotenv import load_dotenv
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama

load_dotenv()

llm = ChatOllama(
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
    model=os.getenv("OLLAMA_MODEL", "qwen3"),
)
parser = JsonOutputParser()
prompt = ChatPromptTemplate.from_messages([
    ("system", "Extract resume details faithfully. Return only valid JSON. Use null for missing scalar values and empty arrays for missing lists."),
    ("human", "Extract contact information, education, experience, projects, skills, certifications, awards, affiliations, and languages from this resume.\n\n{resume_text}"),
])
chain = prompt | llm | parser


def extract_resume(resume_text: str) -> dict:
    """Return structured details for the supplied resume text."""
    result = chain.invoke({"resume_text": resume_text})
    if not isinstance(result, dict):
        raise ValueError("The model response was not a JSON object.")
    return result
