from app.client import client
from app.config import MODEL_NAME

def chat(messages): # 定义 chat 函数，接收对话记录 messages 作为参数
    response = client.chat.completions.create(
        model = MODEL_NAME,
        messages = messages,
        stream = True
    )
    return response.choices[0].message.content # 返回 AI 回答的内容