import mimetypes
import pathlib
import typing

import pandas as pd
from docx import Document
from PyPDF2 import PdfReader

FILE_TYPES: dict = {
    "text": "text",
    "csv": "csv",
    "excel": "excel",
    "word": "word",
    "pdf": "pdf"
}

def parse_minetype(filename: str = "") -> str:
    mime_type, _ = mimetypes.guess_type(filename)
    return next((v for k, v in FILE_TYPES.items() if mime_type and k in mime_type), "unknown")


def parse_content(file_path: typing.Union[pathlib.Path, str], mime_type: str) -> typing.Optional[object]:
    file_path = pathlib.Path(file_path)
    return (
        pd.read_csv(file_path) if "csv" in mime_type else
        pd.read_excel(file_path) if "excel" in mime_type else
        "\n".join(page.extract_text() or "" for page in PdfReader(file_path).pages) if "pdf" in mime_type else
        "\n".join(p.text for p in Document(file_path).paragraphs) if "word" in mime_type else
        file_path.read_text(encoding="utf-8") if "text" in mime_type else
        None
    )

# print(parse_content("dummy_report.pdf", "application/pdf"))
