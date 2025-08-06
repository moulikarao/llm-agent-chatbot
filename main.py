import os
from dotenv import load_dotenv
from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.document_loaders import TextLoader

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")

if not openai_api_key:
    raise ValueError("Please set your OpenAI API key in a .env file.")

# Load and embed documents
loader = TextLoader("data/sample.txt")
docs = loader.load()

embeddings = OpenAIEmbeddings()
db = FAISS.from_documents(docs, embeddings)

# Create QA chain
llm = ChatOpenAI(openai_api_key=openai_api_key)
qa = RetrievalQA.from_chain_type(llm=llm, retriever=db.as_retriever())

# Sample query
query = "What is this project about?"
print(qa.run(query))