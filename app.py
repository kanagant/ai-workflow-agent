from fastapi import FastAPI
from pydantic import BaseModel
from schemas import ExtractionResult
from agent import extract
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI Workflow Automation Agent (Mocked)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class EmailIn(BaseModel):
    text: str

@app.post("/extract", response_model=ExtractionResult)
async def extract_endpoint(payload: EmailIn):
    result = extract(payload.text)
    return result

@app.get("/")
def root():
    return {"message": "AI Workflow Automation Agent (Mocked). POST /extract with JSON {text: ...}"}