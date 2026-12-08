
from pypdf import PdfReader
from docx import Document


def extract_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    # Read PDF files
    if file_name.endswith(".pdf"):

        pdf = PdfReader(uploaded_file)

        if pdf.is_encrypted:
            raise ValueError("This PDF is password-protected.")

        text = ""

        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        if not text.strip():
            raise ValueError(
                "No readable text found. This may be a scanned PDF."
            )

        return text

    # Read DOCX files
    elif file_name.endswith(".docx"):

        document = Document(uploaded_file)

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        for table in document.tables:
            for row in table.rows:
                for cell in row.cells:
                    text += cell.text + " "

        if not text.strip():
            raise ValueError("No readable text found in DOCX file.")

        return text

    else:
        raise ValueError("Unsupported file format.")
