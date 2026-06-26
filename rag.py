import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load all PDFs
documents = []

for file in os.listdir("books"):
    if file.endswith(".pdf"):
        loader = PyPDFLoader(os.path.join("books", file))
        documents.extend(loader.load())

print(f"Loaded {len(documents)} pages")

# Split text
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = splitter.split_documents(documents)

print(f"Created {len(docs)} chunks")

# Embedding Model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create Vector Database
db = FAISS.from_documents(docs, embeddings)

print("Vector Database Ready!")

# Question Loop
while True:

    question = input("\nAsk a question (type exit to quit): ")

    if question.lower() == "exit":
        break

    results = db.similarity_search(question, k=2)

    print("\nAnswer:\n")

    for doc in results:
        print(doc.page_content)
        print("-" * 60)