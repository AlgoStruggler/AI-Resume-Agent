from app.loader import load_pdf
from app.splitter import split_text


texts = load_pdf(
    "resume.pdf"
)


documents = split_text(
    texts
)


for doc in documents:

    print("================")

    print(doc.page_content)