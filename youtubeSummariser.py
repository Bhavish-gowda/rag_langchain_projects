import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import YoutubeLoader

# Your Gemini API Key
os.environ["GOOGLE_API_KEY"] = "AIzaSyD6wcPwTxALqlHfLHUCanpp5Hn-vlgK8UQ"

# Gemini Model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite"
)

# Prompt Template
prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant.

Use the video transcript provided in the context to answer the question.

Context:
{context}

Question:
{question}
""")

# YouTube URL
video_url = "https://youtu.be/LhpZJwUboeI?si=6u-eohCdbXLLyv91"

# Load transcript
loader = YoutubeLoader.from_youtube_url(
    video_url,
    add_video_info=False
)

docs = loader.load()

# Combine transcript text
youtube_text = "\n\n".join(
    doc.page_content for doc in docs
)

# Create chain
chain = prompt | model

# User question
question = input("Ask a question about the video: ")

# Get response
response = chain.invoke({
    "context": youtube_text,
    "question": question
})

print("\nAnswer:\n")
print(response.content)