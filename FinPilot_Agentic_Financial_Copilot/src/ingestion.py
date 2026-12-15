
from pathlib import Path
from pypdf import PdfReader


def read_pdf(file_path):

    reader = PdfReader(str(file_path))

    text = ""

    for page_number, page in enumerate(reader.pages, start=1):

        page_text = page.extract_text() or ""

        text += f"\n[Page {page_number}]\n"
        text += page_text

    return text


def chunk_text(text, chunk_size=1000, overlap=150):

    text = " ".join(text.split())

    chunks = []

    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        chunks.append(text[start:end])

        if end == len(text):
            break

        start = end - overlap

    return chunks


def process_document(file_path):

    text = read_pdf(file_path)

    chunks = chunk_text(text)

    return chunks
