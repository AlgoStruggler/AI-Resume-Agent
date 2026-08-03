import chromadb

# 创建（或打开）本地数据库
client = chromadb.PersistentClient(path="./data/chroma")

# 获取（或创建）一个集合
collection = client.get_or_create_collection(
    name = "resume"
)

collection.add(
    documents = [
        "Python 是一门编程语言。",
        "LangChain 是一个 LLM 开发框架。",
        "红烧牛肉面很好吃。"
    ],
    ids = [
        "1",
        "2",
        "3"
    ]
)

results = collection.query(
    query_texts = [
        "我想学习 AI-Agent 开发"
    ],
    n_results = 2
)

print(results)

print("数据库连接成功！")