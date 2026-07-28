import os

from dotenv import load_dotenv
from openai import OpenAI

# 加载 .env 文件中的环境变量
load_dotenv()

# 创建 DeepSeek 客户端
client = OpenAI(
    api_key = os.getenv("DEEPSEEK_API_KEY"),
    base_url = "https://api.deepseek.com"
)

# 发送请求
response = client.chat.completions.create(
    model = "deepseek-chat",
    messages = [
        {
            "role" : "user",
            "content" : "你好，请介绍一下你自己。"
        }
    ]
)

print(response.choices[0].message.content)