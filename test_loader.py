from app.loader import load_pdf


texts = load_pdf(
    "resume.pdf"
)


for text in texts:

    print("================")

    print(text)