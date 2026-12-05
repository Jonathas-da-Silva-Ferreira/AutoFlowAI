from datatime import datetime

from pydantic import BaseModel, EmailStr

class EmailCreate(BaseModel): 
    sender: EmailStr
    subject: str
    body: str 
    received_at: datetime 