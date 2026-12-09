import mysql.connector
from mysql.connector import Error


def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="admin4680",
            database="autoflowai",
            connection_timeout=5,
            use_pure=True
    )

        if connection.is_connected():
            print("Conexão com MySQL realizada com sucesso!")

        return connection

    except Error as e:
        print(f"Erro ao conectar ao MySQL: {e}")
        return None
