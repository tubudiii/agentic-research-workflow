import os

if os.path.exists("/opt/homebrew/lib"):
    os.environ.setdefault("DYLD_FALLBACK_LIBRARY_PATH",
                          f"/opt/homebrew/lib:/usr/local/lib:{os.environ.get('DYLD_FALLBACK_LIBRARY_PATH', '')}")
    os.environ.setdefault("DYLD_LIBRARY_PATH",
                          f"/opt/homebrew/lib:{os.environ.get('DYLD_LIBRARY_PATH', '')}")

from app.modules.research.tasks import research_task
from app.modules.research.schema import ResearchInput
from fastapi import FastAPI
from dotenv import load_dotenv
from scalar_fastapi import get_scalar_api_reference

load_dotenv()

app = FastAPI()

@app.post("/research", summary="University Research Analysis", description="Generate a university research report based on a given academic topic.")
def do_research(body: ResearchInput):

    research_task.delay(body.topic)
    
    return {"message": "Processing!"}

@app.get("/scalar")
def get_scalar():
    return get_scalar_api_reference(
        openapi_url=app.openapi_url,
        title=app.title,
    )