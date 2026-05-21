from PyPDF2 import PdfReader

def extract_txt(file_path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def extract_pdf(file_path):
    reader = PdfReader(file_path)
    content = ""

    for page in reader.pages:
        text = page.extract_text()
        if text:
            content += text

    return content
