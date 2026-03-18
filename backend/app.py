from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .models import QueryRequest, QueryResponse
from .rag import answer_question

app = FastAPI(title="SkillBridge API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten in production
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/query", response_model=QueryResponse)
def query(req: QueryRequest):
    try:
        result = answer_question(req.question, req.persona)
        return result
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))