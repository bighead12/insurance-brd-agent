from strands import tool
from typing import Dict, List, Any
import json


@tool
def read_document(file_path: str) -> Dict[str, Any]:
    """
    Read and extract text content from various document formats.

    Supported formats: .txt, .md, .docx, .pdf, .xlsx

    Args:
        file_path: Path to the document file

    Returns:
        Dictionary with extracted text and metadata
    """
    import os

    ext = os.path.splitext(file_path)[1].lower()

    if ext in [".txt", ".md"]:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
        return {"content": content, "format": ext, "source": file_path}

    elif ext == ".docx":
        from docx import Document

        doc = Document(file_path)
        content = "\n".join([p.text for p in doc.paragraphs])
        return {"content": content, "format": ext, "source": file_path}

    elif ext == ".pdf":
        import pymupdf

        doc = pymupdf.open(file_path)
        content = "\n".join([page.get_text() for page in doc])
        return {"content": content, "format": ext, "source": file_path}

    elif ext == ".xlsx":
        from openpyxl import load_workbook

        wb = load_workbook(file_path, data_only=True)
        content = []
        for sheet in wb.sheetnames:
            ws = wb[sheet]
            for row in ws.iter_rows(values_only=True):
                content.append(" | ".join([str(cell) if cell else "" for cell in row]))
        return {"content": "\n".join(content), "format": ext, "source": file_path}

    return {"error": "Unsupported file format"}


@tool
def extract_requirements(document_text: str) -> Dict[str, Any]:
    """
    Extract and categorize requirements from document text.

    Identifies functional, non-functional, and compliance requirements.

    Args:
        document_text: The raw text content from documents

    Returns:
        Dictionary with categorized requirements
    """
    # This will be handled by the LLM with the tool
    pass


@tool
def parse_meeting_notes(notes: str) -> Dict[str, Any]:
    """
    Parse meeting notes and extract requirements, stakeholders, and action items.

    Args:
        notes: Raw meeting notes text

    Returns:
        Structured meeting analysis
    """
    pass
