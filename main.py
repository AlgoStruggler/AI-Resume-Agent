from app.chat import chat

messages = []

while True: # 多轮对话
    question = input() # 用户输入问题

    if question.lower() in ["exit", "quit"]: # 如果用户输入 exit 或 quit，则退出循环
        print("👋 再见，欢迎下次使用！")
        break

    messages.append(
        {
            "role" : "user",
            "content" : question
        }
    )

    answer = chat(messages) # 调用 chat 函数获取 AI 回答

    messages.append( # 将 AI 回答添加到对话记录中
        {
            "role" : "assistant",
            "content" : answer
        }
    )

    print(messages) # 打印对话记录

    print("\nAI: ") # 打印 AI 回答前的提示
    print(answer) # 打印 AI 回答