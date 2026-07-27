"""
extractor.py

Purpose
-------
Convert raw resume text into structured JSON using Groq.

Responsibilities
----------------
1. Create extraction prompt
2. Send prompt to Groq
3. Parse JSON response
4. Validate required fields
5. Return structured dictionary
"""

import json
from typing import Any, Dict

from llm.groq_client import GroqClient


class ResumeExtractor:

    def __init__(self):
        self.llm = GroqClient()

    def _build_prompt(self, resume_text: str) -> str:
        """
        Create extraction prompt.
        """

        return f"""
You are an expert Resume Parser.

Extract information from the following resume.

Return ONLY valid JSON.

Do not explain anything.

Do not use markdown.

Do not wrap JSON inside ```.

Use this exact schema.

{{
    "name": "",
    "email": "",
    "phone": "",
    "skills": [],
    "projects": [
        {{
            "name": "",
            "description": "",
            "technologies": []
        }}
    ],
    "experience": [
        {{
            "company": "",
            "role": "",
            "duration": ""
        }}
    ],
    "education": [
        {{
            "degree": "",
            "college": "",
            "year": ""
        }}
    ]
}}

Resume

{resume_text}
"""

    def _validate(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Ensure expected keys always exist.
        """

        defaults = {
            "name": "",
            "email": "",
            "phone": "",
            "skills": [],
            "projects": [],
            "experience": [],
            "education": []
        }

        for key, value in defaults.items():
            data.setdefault(key, value)

        return data

    def extract(self, resume_text: str) -> Dict[str, Any]:
        """
        Extract structured information from resume.

        Parameters
        ----------
        resume_text : str

        Returns
        -------
        dict
        """

        prompt = self._build_prompt(resume_text)

        response = self.llm.generate(prompt)

        try:

            data = json.loads(response)

        except json.JSONDecodeError as e:

            raise ValueError(
                "Groq returned invalid JSON.\n\n"
                f"Response:\n{response}"
            ) from e

        return self._validate(data)