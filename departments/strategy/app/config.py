import os 
from functools import lru_cache 

from dotenv import find_dotenv, load_dotenv 
from groq import AsyncGroq 


env_path = find_dotenv(usecwd=True) 

if env_path: 
    load_dotenv(env_path) 
    
    GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-120b"
)


@lru_cache(maxsize=1)
def get_groq_client() -> AsyncGroq:
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing. Check your root .env file."
        )

    return AsyncGroq(api_key=api_key)
