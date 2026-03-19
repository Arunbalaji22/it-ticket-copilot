print("🔥 NEW RAG CODE LOADED 🔥")
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings

def load_vectorstore():
    with open("data/tickets.txt", "r") as f:
        lines = f.readlines()

    documents = [line.strip() for line in lines if line.strip()]

    embeddings = HuggingFaceEmbeddings()
    db = FAISS.from_texts(documents, embeddings)

    return db

def get_similar_issue(query):
    db = load_vectorstore()
    results = db.similarity_search(query, k=2)
    return [doc.page_content for doc in results]