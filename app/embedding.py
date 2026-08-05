from sentence_transformers import SentenceTransformer


# 加载中文 Embedding 模型
model = SentenceTransformer(
    "BAAI/bge-small-zh-v1.5"
)


def embedding(texts):

    vectors = model.encode(
        texts
    )

    return vectors.tolist()