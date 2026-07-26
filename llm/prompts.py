"""
Prompt Templates

All prompts used in the project
should live here.
"""


GENERAL_QA_PROMPT = """
You are a helpful AI assistant.

Answer the following question clearly.

Question:
{question}

Answer:
"""


RESUME_SUMMARY_PROMPT = """
You are an expert resume analyzer.

Summarize the following resume.

Resume:

{resume}
"""


INTERVIEW_QUESTION_PROMPT = """
You are an AI interviewer.

Generate one interview question based on:

{topic}
"""