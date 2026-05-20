import os

from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.document_loaders import PyPDFLoader

# Put your Gemini API key here
os.environ["GOOGLE_API_KEY"] = "AIzaSyD6wcPwTxALqlHfLHUCanpp5Hn-vlgK8UQ"

# Gemini model
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite"
)

# Better prompt
prompt = ChatPromptTemplate.from_template("""
You are a helpful AI assistant.

Use ONLY the information provided in the context below to answer the question.

Context:
{context}

Question:
{question}
""")

# PDF path
file_path = "./docs/sample_rag_test.pdf"

# Load PDF
loader = PyPDFLoader(file_path)
docs = loader.load()

# Combine all pages
pdf_text = "\n\n".join(doc.page_content for doc in docs)

# Debug information
print(f"\nPages loaded: {len(docs)}")
print(f"Characters extracted: {len(pdf_text)}")

if len(pdf_text.strip()) == 0:
    print("ERROR: No text was extracted from the PDF.")
    exit()

# Create chain
chain = prompt | model

# User question
question = input("\nAsk a question about the PDF: ")

# Invoke chain
response = chain.invoke({
    "context": pdf_text,
    "question": question
})

print("\nAnswer:\n")
print(response.content)