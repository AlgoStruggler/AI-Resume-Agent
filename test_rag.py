from app.rag import rag

question = input("请输入问题：")

response = rag(question)

answer = ""

print("\nAI：", end="")

for chunk in response:

    content = chunk.choices[0].delta.content

    if content:
        answer += content
        print(content, end = "", flush = True)

print()