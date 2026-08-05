from pypdf import PdfReader


def load_pdf(path):

    reader = PdfReader(path)

    texts = []

    for page in reader.pages:

        text = page.extract_text()

        if text:
            texts.append(text)


    return texts