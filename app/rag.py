import chromadb

from app.embedding import embedding
from app.chat import chat


client = chromadb.PersistentClient(
    path = "./data/chroma"
)


collection = client.get_collection(
    name = "resume"
)


def rag(question):

    # 1. 用户问题转向量
    query_vector = embedding(
        [
            question
        ]
    )


    # 2. 向量搜索
    results = collection.query(
        query_embeddings = query_vector,
        n_results = 4
    )

    print("======检索结果======")

    for doc in results["documents"][0]:
        print(doc)
        print("----------------")


    # 3. 获取相关文本
    documents = results["documents"][0]


    context = "\n".join(
        results["documents"][0]
    )

    # 4. 构造 Prompt

    messages = [
        {
            "role":"system",
            "content":
            """
                你是一名AI助手。
                请根据参考资料回答问题。
                如果资料没有答案，请说明不知道。
            """
        },
        {
            "role":"user",
            "content":
            f"""
                参考资料：

                {context}


                用户问题：

                {question}
            """
        }
    ]


    # 5. 调DeepSeek

    answer = chat(messages)


    return answer