import os
from dotenv import load_dotenv

load_dotenv()

GAPGPT_API_KEY = os.getenv("GAPGPT_API_KEY","")
GAPGPT_BASE_URL = "https://api.gapgpt.app/v1"
LLM_MODEL = "gpt-4o"
MAX_TOKENS = 2048