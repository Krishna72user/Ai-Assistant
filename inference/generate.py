import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv() 

class PersonalAssistant():
    def __init__(self):
        self.client = Groq(
            api_key=os.environ.get("GROQ_API_KEY"),
        )
        
    def generate(self,query):
        chat_completion = self.client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant.You generate medium , relevant and complete outputs in 300 tokens."
                },
                {
                    "role": "user",
                    "content": query,
                }
            ],
            model="llama-3.3-70b-versatile",
            temperature=0.2,
        )
        return chat_completion.choices[0].message.content

    def summarize_email(self,email):
        chat_completion = self.client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a email summarizer."
                },
                {
                    "role": "user",
                    "content": email,
                }
            ],
            model="llama-3.3-70b-versatile",
            max_completion_tokens=300
        )
        return chat_completion.choices[0].message.content
    