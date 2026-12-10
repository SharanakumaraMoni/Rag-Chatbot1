# Main entry point for the RAG Chatbot
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI IT Support API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}
if __name__ == "__main__":
    print("RAG Chatbot is ready!")
