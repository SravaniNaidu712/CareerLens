from pypdf import PdfReader
from docx import Document


def extract_text_from_pdf(uploaded_file):
    """Extract text from a PDF resume."""

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text.strip()


def extract_text_from_docx(uploaded_file):
    """Extract text from a DOCX resume."""

    document = Document(uploaded_file)

    text = ""

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text += paragraph.text + "\n"

    return text.strip()


def extract_resume_text(uploaded_file):
    """Extract text from either PDF or DOCX."""

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):
        return extract_text_from_pdf(uploaded_file)

    elif file_name.endswith(".docx"):
        return extract_text_from_docx(uploaded_file)

    else:
        return ""
