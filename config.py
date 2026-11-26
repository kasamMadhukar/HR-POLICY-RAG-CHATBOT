import os
from dotenv import load_dotenv


load_dotenv()
GROQ_API_KEY=os.getenv("GROQ_API_KEY")
JINA_API_KEY=os.getenv("JINA_API_KEY")

DATA_FILE_PATH=os.path.join("data","hr_policy.txt")
VECTOR_STORE_PATH=os.path.join("data","FAISS_INDEX")

LLM_MODEL_NAME="openai/gpt-oss-120b"
EMBEDDINGS_MODEL_NAME="jina-embeddings-v3"

CHUNCK_SIZE=500
CHUNCK_OVERLAP=50
TOP_K_RESULTS=3

SYSTEM_PROMPT=("YOU ARE FRIENDLY HR ASSISTANCE.ALWAYS USE THE HR POLICY TO LOOK")

def check_api_keys() -> None:
    if not GROQ_API_KEY:
        raise ValueError("missing groq_api_key go and check in .env")
    if not JINA_API_KEY:
        raise ValueError("missing jina-api-key go and check in .env")
