from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_email():
    return {"message": "Lista de email"}

@router.get("/count")
def count_emails():
    return {
            "total: ": 0,   
            "message": "Quantidade de emails cadastrados"
            }

