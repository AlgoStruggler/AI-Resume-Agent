from app.rag import rag


question = input(
    "请输入问题："
)


answer = rag(question)


print("\nAI:")

print(answer)