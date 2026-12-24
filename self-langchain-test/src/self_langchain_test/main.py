from dotenv import load_dotenv
import os
from langchain_google_genai import ChatGoogleGenerativeAI



load_dotenv() # .env 호출
GEMINI_KEY = os.getenv("GOOGLE_API_KEY")

model = ChatGoogleGenerativeAI(model="gemini-3.5-flash", api_key=GEMINI_KEY)
response = model.invoke("hello").content
print(response)
