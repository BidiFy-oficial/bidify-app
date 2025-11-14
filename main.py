from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "BidiFy Online"}

@app.get("/health")
def health():
    return {"status": "online"}

@app.get("/api/leiloes")
def leiloes():
    return {"leiloes": ["Honda Civic", "Apartamento"]}
