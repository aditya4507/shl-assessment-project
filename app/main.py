from fastapi import FastAPI
from app.routes.chat import router

app = FastAPI(title="SHL Conversational Recommender")

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}