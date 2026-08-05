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


with open(
    "knowledge/resume.txt",
    "r",
    encoding="utf-8"
) as f:

    text = f.read()

texts = [
    t.strip()
    for t in text.split("========================")
    if t.strip()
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

ids = [str(i) for i in range(len(texts))]

collection.add(
    documents=texts,
    ids = ids,
    embeddings = vectors
)


print("数据添加成功")


results = collection.query(
    query_embeddings=query_vector,
    n_results=2
)


print(results)

print("数据库连接成功！")