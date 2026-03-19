from fastapi import FastAPI
from rag import get_similar_issue

app = FastAPI()

@app.get("/")
def home():
    return {"message": "IT Ticket Copilot Running"}

@app.get("/ask")
def ask(query: str):
    results = get_similar_issue(query)

    response = f"""
Based on similar past IT tickets, here are some possible solutions:

"""

    for i, res in enumerate(results, 1):
        response += f"{i}. {res}\n"

    response += "\nIf the issue continues, please contact IT support."

    return {
        "query": query,
        "ai_response": response
    }