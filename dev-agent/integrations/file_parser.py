"""
DEV — File Parser Integration
Parses PDF, DOCX, TXT, CSV, and Excel files.
"""
import io


def parse_file(uploaded_file) -> str:
    """
    Parse an uploaded file and return its text content.

    Supports: PDF, DOCX, TXT, MD, CSV, XLSX
    """
    if uploaded_file is None:
        return ""

    filename = uploaded_file.name.lower()

    try:
        if filename.endswith(".pdf"):
            return _parse_pdf(uploaded_file)
        elif filename.endswith(".docx"):
            return _parse_docx(uploaded_file)
        elif filename.endswith((".txt", ".md")):
            return uploaded_file.read().decode("utf-8", errors="replace")
        elif filename.endswith(".csv"):
            return _parse_csv(uploaded_file)
        elif filename.endswith((".xlsx", ".xls")):
            return _parse_excel(uploaded_file)
        else:
            return uploaded_file.read().decode("utf-8", errors="replace")
    except Exception as e:
        return f"Error parsing file: {str(e)}"


def _parse_pdf(file) -> str:
    """Extract text from a PDF file."""
    try:
        from PyPDF2 import PdfReader
        reader = PdfReader(io.BytesIO(file.read()))
        text_parts = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
        return "\n\n".join(text_parts)
    except ImportError:
        return "PyPDF2 not installed. Run: pip install PyPDF2"
    except Exception as e:
        return f"PDF parsing error: {str(e)}"


def _parse_docx(file) -> str:
    """Extract text from a DOCX file."""
    try:
        from docx import Document
        doc = Document(io.BytesIO(file.read()))
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        return "\n\n".join(paragraphs)
    except ImportError:
        return "python-docx not installed. Run: pip install python-docx"
    except Exception as e:
        return f"DOCX parsing error: {str(e)}"


def _parse_csv(file) -> str:
    """Parse CSV file and return a text summary."""
    try:
        import pandas as pd
        df = pd.read_csv(file)
        summary = [
            f"CSV File: {file.name}",
            f"Shape: {df.shape[0]} rows × {df.shape[1]} columns",
            f"Columns: {', '.join(df.columns.tolist())}",
            f"\nFirst 10 rows:\n{df.head(10).to_string(index=False)}",
        ]
        return "\n".join(summary)
    except Exception as e:
        return f"CSV parsing error: {str(e)}"


def _parse_excel(file) -> str:
    """Parse Excel file and return a text summary."""
    try:
        import pandas as pd
        df = pd.read_excel(file)
        summary = [
            f"Excel File: {file.name}",
            f"Shape: {df.shape[0]} rows × {df.shape[1]} columns",
            f"Columns: {', '.join(df.columns.tolist())}",
            f"\nFirst 10 rows:\n{df.head(10).to_string(index=False)}",
        ]
        return "\n".join(summary)
    except Exception as e:
        return f"Excel parsing error: {str(e)}"


def validate_file(uploaded_file, max_size_mb: int = 10) -> tuple:
    """
    Validate an uploaded file.

    Returns:
        (is_valid: bool, error_message: str)
    """
    if uploaded_file is None:
        return False, "No file uploaded"

    # Check file size
    file_size_mb = uploaded_file.size / (1024 * 1024)
    if file_size_mb > max_size_mb:
        return False, f"File too large ({file_size_mb:.1f}MB). Max: {max_size_mb}MB"

    # Check file type
    allowed = {
        ".pdf", ".docx", ".txt", ".md", ".csv", ".xlsx", ".xls",
        ".py", ".js", ".ts", ".java", ".cpp", ".go", ".rs", ".sql", ".sh",
    }
    ext = "." + uploaded_file.name.rsplit(".", 1)[-1].lower() if "." in uploaded_file.name else ""
    if ext not in allowed:
        return False, f"File type '{ext}' not supported"

    return True, ""
