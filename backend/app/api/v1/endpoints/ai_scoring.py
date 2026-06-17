from fastapi import APIRouter

router = APIRouter()

@router.post("/score")

def score_lead():

    return {
        "score": 88,
        "category": "HOT",
        "insights": "High-value lead"
    }