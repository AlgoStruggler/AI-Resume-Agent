from app.client import client
from app.config import MODEL_NAME


def chat(messages):

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages
    )

    return response.choices[0].message.content