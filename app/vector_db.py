import chromadb

# 创建一个持久化的 ChromaDB 客户端实例，指定数据存储路径为 "./data/chroma"
client = chromadb.PersistentClient(path="./data/chroma")

# 获取名为 "collection" 的集合，如果不存在则创建一个新的集合
collection = client.get_or_create_collection(
    name = "resume"
)

print("数据库连接成功！")

collection.add(
    documents = [
        "熟悉 Python、FastAPI、LangChain，有 RAG 项目经验"
    ],
    ids = ["resume_demo_001"]
)

collection.add(
    documents = [
        "5年Java后端开发经验，熟悉Spring Boot、MySQL、Redis、Kafka，有高并发系统设计经验",
        "3年Python开发经验，擅长FastAPI、Django、爬虫，熟悉LangChain和RAG技术",
        "2年产品经理经验，负责过B端SaaS产品设计，熟练使用Axure、Figma，具备数据分析能力",
        "4年前端开发经验，精通Vue3、React、TypeScript，有组件库开发经验",
        "应届毕业生，计算机专业，熟悉Python、SQL、Linux，有机器学习项目经验"
    ],
    ids = ["resume_001", "resume_002", "resume_003", "resume_004", "resume_005"]
)

print(collection.get())

print("数据添加成功！")

results = collection.query(
    query_texts = ["红烧牛肉面"],
    n_results = 1
)

# 查询1
results = collection.query(
    query_texts=["有Java经验的人"],
    n_results=1
)
print(results["documents"])

# 查询2
results = collection.query(
    query_texts=["会Python和AI的人"],
    n_results=1
)
print(results["documents"])

# 查询3
results = collection.query(
    query_texts=["做产品设计的"],
    n_results=1
)
print(results["documents"])

print("\n查询结果：", end = "")
print(results["documents"]) # 输出查询结果的文档内容