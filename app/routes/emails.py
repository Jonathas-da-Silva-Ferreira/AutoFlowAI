from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_email():
    return {"message": "Lista de email"}