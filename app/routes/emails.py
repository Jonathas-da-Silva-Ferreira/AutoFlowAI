from fastapi import APIRouter
from app.schemas.emails import EmailCreate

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

@router.post("/")
def create_email(email: EmailCreate):
    return{
        "message": "E-mail Recebido com sucesso:",
        "email": email
    }
