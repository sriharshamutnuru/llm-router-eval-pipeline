from fastapi import APIRouter

router=APIRouter()

@router.get("/health")
def healthy():
    return{
        "status":"Healthy"
    }