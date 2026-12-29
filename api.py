from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def greet():
    return "API is running!"

from schemas.models import ResearchRequest
from workflow.graph import run_research_workflow

@app.post("/research")
def get_research(request: ResearchRequest):
    result =  run_research_workflow(request=request)
    return {"report" : result["report_draft"]}