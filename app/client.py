from openai import OpenAI

from app.config import DEEPSEEK_API_KEY, BASE_URL, MODEL_NAME

client = OpenAI(
    api_key = DEEPSEEK_API_KEY,
    base_url = BASE_URL
)