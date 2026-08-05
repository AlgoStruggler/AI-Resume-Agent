import chromadb

from app.loader import load_pdf
from app.splitter import split_text
from app.embedding import embedding


client = chromadb.PersistentClient(
    path = "./data/chroma"
)

try:
    client.delete_collection(
        name="knowledge"
    )
    print("旧数据库删除成功")
except:
    pass

collection = client.get_or_create_collection(
    name="resume"
)


# 1.读取PDF

texts = load_pdf(
    "resume.pdf"
)


# 2.文本切片

documents = split_text(
    "\n".join(texts)
)


# 3.取文本内容

chunks = []

for doc in documents:
    chunks.append(
        doc.page_content
    )


# 4.生成向量

vectors = embedding(
    chunks
)



# 5.写入数据库

collection.add(
    documents=[
        doc.page_content
        for doc in documents
    ],
    ids=[
        str(i)
        for i in range(len(documents))
    ]
)


print("简历已经写入向量数据库")


print(
    collection.count()
)
