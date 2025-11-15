# API KEY
# MODEL
# PROMPT

import os
from dotenv import load_dotenv
load_dotenv()

from langchain.chat_models import init_chat_model
llm=init_chat_model(
    model="gemini-2.5-flash",model_provider="google-genai"
)
while True:
    query=input("Enter your query: ")
    if query=="exit":
        break
    response=llm.invoke(query)
    print(response.content)