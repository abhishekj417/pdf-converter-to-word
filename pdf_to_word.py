import pdfplumber
from docx import Document

def pdf_to_word(pdf_path, word_path):
    with pdfplumber.open(pdf_path) as pdf:
        doc = Document()
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                doc.add_paragraph(text)
        doc.save(word_path)
    return word_path
