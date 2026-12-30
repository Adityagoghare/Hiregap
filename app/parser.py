import io
MAX = 5 * 1024 * 1024

def extract_text(filename: str, data: bytes) -> str:
    if len(data) > MAX:
        raise ValueError("File is larger than 5 MB.")
    n = (filename or "").lower()
    if n.endswith(".pdf"):
        import pdfplumber
        with pdfplumber.open(io.BytesIO(data)) as pdf:
            return "\n".join((p.extract_text() or "") for p in pdf.pages)
    if n.endswith(".docx"):
        import docx
        d = docx.Document(io.BytesIO(data))
        parts = [p.text for p in d.paragraphs]
        for t in d.tables:
            for row in t.rows:
                parts.append(" ; ".join(c.text for c in row.cells))
        return "\n".join(parts)
    if n.endswith(".txt"):
        return data.decode("utf-8", "ignore")
    raise ValueError("Upload a PDF, DOCX or TXT file.")
