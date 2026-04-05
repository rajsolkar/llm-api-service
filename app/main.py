from fastapi import FastAPI
from app.routes import llm_routes

app = FastAPI(title="LLM API Service")

app.include_router(llm_routes.router)

@app.get("/")
def root():
    return {"message": "LLM API Service Running"}

@app.get("/health")
def health():
    return {"status": "ok"}