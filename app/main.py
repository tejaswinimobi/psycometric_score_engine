from fastapi import FastAPI
from app.schemas import AssessmentRequest
from app.psychometric_engine import run_psychometric_assessment

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Psychometric API Running"
    }


@app.post("/assess")
def assess_user(request: AssessmentRequest):

    results = run_psychometric_assessment(
        set_name=request.set_name,
        user_responses=request.user_responses
    )

    return results