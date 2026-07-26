"""
Chains

Combines: 

prompt 
+ 
Groq Client

Return 
LLM Output
"""

from llm.groq_client import GroqClient
from llm.prompts import GENERAL_QA_PROMPT

class LLMChain:

    def __init__(self):

        self.llm=GroqClient()

    def ask(self,question:str)->str:
        prompt=GENERAL_QA_PROMPT.format(
            question=question
        )  
        response = self.llm.generate(prompt)

        return response  

        


