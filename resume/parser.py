"""
parser.py

Purpose:
--------
Extract raw text from a PDF resume.

Responsibilities:
-----------------
1. Read PDF using PyMuPDF.
2. Extract text page by page.
3. Clean the extracted text.
4. Return the complete resume text.

This module DOES NOT:
---------------------
- Call the LLM
- Extract skills
- Parse sections
- Generate candidate profiles
"""

from pathlib import Path
import fitz  # PyMuPDF


class ResumeParser:
    """
    Extracts text from PDF resumes.
    """

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)

    def validate_file(self) -> None:
        """
        Validate the input PDF file.
        """

        if not self.file_path.exists():
            raise FileNotFoundError(
                f"Resume not found: {self.file_path}"
            )

        if self.file_path.suffix.lower() != ".pdf":
            raise ValueError(
                "Only PDF files are supported."
            )

    @staticmethod
    def clean_text(text: str) -> str:
        """
        Clean extracted resume text.
        """

        if not text:
            return ""

        lines = []

        for line in text.splitlines():
            line = line.strip()

            if line:
                lines.append(line)

        return "\n".join(lines)

    def extract_text(self) -> str:
        """
        Extract complete text from PDF.

        Returns
        -------
        str
            Complete cleaned resume text.
        """

        self.validate_file()

        document = fitz.open(self.file_path)

        pages = []

        try:

            for page in document:
                page_text = page.get_text("text")
                pages.append(page_text)

        finally:
            document.close()

        full_text = "\n".join(pages)

        return self.clean_text(full_text)