from app.chat import chat

messages = [
    {
        "role" : "system",
        "content": 
        '''
        你是一名拥有10年经验的互联网HR。

        你的职责：

        1. 分析简历
        2. 找出问题
        3. 给出修改建议
        4. 输出 Markdown
        5. 不要编造经历
        6. 如果信息不足，要主动询问
        7. 使用专业但易懂的语言
        '''
    }
]

while True: # 多轮对话
    question = input("请输入您的问题: ") # 用户输入问题

    if question.lower() in ["exit", "quit"]: # 如果用户输入 exit 或 quit，则退出循环
        print("👋 再见，欢迎下次使用！")
        break

    messages.append(
        {
            "role" : "user",
            "content" : question
        }
    )

    answer = "" # 初始化 AI 回答为空字符串

    response = chat(messages) # 调用 chat 函数，获取 AI 回答

    print("\nAI: ", end = "") # 打印 AI 回答前的提示
    for chunk in response: # 遍历 AI 回答的每一部分
        content = chunk.choices[0].delta.content # 获取 AI 回答的内容
        if content: # 如果内容不为空，则打印出来
            ans += content
            print(content, end = "", flush = True) # 打印 AI 回答的内容，end = "" 表示不换行，flush = True 表示立即刷新输出缓冲区

    messages.append( # 将 AI 回答添加到对话记录中
        {
            "role" : "assistant",
            "content" : answer
        }
    )

    # print(messages) # 打印对话记录
    # print(answer) # 打印 AI 回答