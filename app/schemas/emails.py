from pydantic import BaseModel, EmailStr

class EmailCreate(BaseModel): 
    sender: EmailStr
    subject: str
    body: str