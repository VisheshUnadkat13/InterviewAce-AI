""""
Groq Client 

Responsibilities:
1) Load Groq API from .env
2) Initialize Groq Client
3) Send Prompt
4) Return LLM Response

"""

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

class groqClient: 
    def __init__(self):

        api_key=os.getenv("GROQ_API_KEY")


        if not api_key:
            raise ValueError(
                "Groq API Key is not found. Please Add it to .env"
            )

        self.client=Groq(api_key=api_key)

        self.model= "llama-3.3-70b-versatile"

    def generate(self,prompt:str)->str:
        """
        send prompt to the groq
        Return response text
        """

        response = self.client.chat.completions.create(
            model=self.model,

            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ],

            temperature=0.4,
            max_tokens=1024,
        )

        return response.choices[0].message.content.strip()