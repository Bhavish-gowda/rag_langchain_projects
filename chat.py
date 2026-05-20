import os
from langchain_google_genai import ChatGoogleGenerativeAI

os.environ["GOOGLE_API_KEY"] = "AIzaSyD6wcPwTxALqlHfLHUCanpp5Hn-vlgK8UQ"

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite"
)

response = llm.invoke("What is LangChain?")

print(response.content)