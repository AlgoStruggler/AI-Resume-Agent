import os

from dotenv import load_dotenv

# 加载 .env 文件
load_dotenv()

# 从环境变量中读取 API Key
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")

# DeepSeek API 地址
BASE_URL = "https://api.deepseek.com"

# 默认模型
MODEL_NAME = "deepseek-chat"