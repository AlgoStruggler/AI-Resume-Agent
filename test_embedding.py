from app.embedding import embedding


texts = [
    "Python开发工程师",
    "红烧牛肉面"
]


vectors = embedding(texts)


print("向量数量:", len(vectors))

print("第一个向量维度:", len(vectors[0]))

print(vectors[0][:10])