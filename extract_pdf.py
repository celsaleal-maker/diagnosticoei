import PyPDF2
import json

pdf_path = '/vercel/sandbox/uploads/APG 5 - Doença de Chagas.pdf'

with open(pdf_path, 'rb') as file:
    pdf_reader = PyPDF2.PdfReader(file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"

print(text)
