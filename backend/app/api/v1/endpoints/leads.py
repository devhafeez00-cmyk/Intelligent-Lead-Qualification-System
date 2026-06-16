from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def get_leads():

    return {
        "message": "All leads"
    }

@router.post("/")
def create_lead():

    return {
        "message": "Lead created"
    }