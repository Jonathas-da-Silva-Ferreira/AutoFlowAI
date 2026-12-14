from fastapi import APIRouter, HTTPException
from app.schemas.emails import EmailCreate
from app.database.connection import create_connection
from mysql.connector import Error

router = APIRouter()


@router.get("/")
def list_email():

    connection = create_connection()

    if connection is None:
        raise HTTPException(
            status_code=500,
            detail="Erro ao conectar ao banco de dados"
        )

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        sql = "SELECT * FROM emails"

        cursor.execute(sql)

        emails = cursor.fetchall()

        return {
            "total": len(emails),
            "emails": emails
        }

    except Error as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao buscar e-mails: {str(e)}"
        )

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

@router.get("/count")
def count_emails():

    


@router.get("/count")
def count_emails():

    connection = create_connection()

    if connection is None:
        raise HTTPException(
            status_code=500,
            detail="Erro ao conectar ao banco de dados"
        )

    cursor = None

    try:
        cursor = connection.cursor()

        sql = "SELECT COUNT(*) FROM emails"

        cursor.execute(sql)

        total = cursor.fetchone()[0]

        return {
            "total": total,
            "message": "Quantidade de emails cadastrados"
        }

    except Error as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao contar e-mails: {str(e)}"
        )

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

@router.post("/")
def create_email(email: EmailCreate):

    connection = create_connection()

    if connection is None:
        raise HTTPException(
            status_code=500,
            detail="Erro ao conectar ao banco de dados"
        )

    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            INSERT INTO emails (sender, subject, body, received_at)
            VALUES (%s, %s, %s, %s)
        """

        values = (
            email.sender,
            email.subject,
            email.body,
            email.received_at
        )

        cursor.execute(sql, values)

        connection.commit()

        return {
            "message": "E-mail salvo com sucesso!",
            "id": cursor.lastrowid,
            "sender": email.sender,
            "subject": email.subject
        }

    except Error as e:
        connection.rollback()
        raise HTTPException(
            status_code=500,
            detail=f"Erro ao salvar e-mail: {str(e)}"
        )

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
