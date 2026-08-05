import chromadb

from app.embedding import embedding


client = chromadb.PersistentClient(
    path="./data/chroma"
)


collection = client.get_or_create_collection(
    name="knowledge",
    metadata={
        "hnsw:space": "cosine"
    }
)


texts = [
    "Python 是一门编程语言。",
    "LangChain 是一个 LLM 开发框架。",
    "红烧牛肉面很好吃。"
]


# 文档向量
vectors = embedding(texts)


# 用户问题向量
query = "我想学习 AI-Agent 开发"

query_vector = embedding(
    [
        query
    ]
)


collection.add(
    documents=texts,
    ids=[
        "1",
        "2",
        "3"
    ],
    embeddings=vectors
)


print("数据添加成功")


results = collection.query(
    query_embeddings=query_vector,
    n_results=2
)


print(results)

print("数据库连接成功！")