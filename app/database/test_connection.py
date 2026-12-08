from app.database.connection import create_connection

connection = create_connection()

if connection:
    print("Banco de dados conectado!")
    connection.close()
    print("Conexão encerrada.")
else:
    print("Não foi possível conectar ao banco.")