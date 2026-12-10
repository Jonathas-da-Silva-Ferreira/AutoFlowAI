from app.database.connection import create_connection

connection = create_connection()

if connection:
    curso = None

    try:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS emails (
                id INT AUTO_INCREMENT PRIMARY KEY,
                sender VARCHAR(255) NOT NULL,
                subject VARCHAR(255),
                body TEXT,
                received_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        print("Tabela emails criada com sucesso!")

    except Exception as e:
        print(f"Error ao criar tabela{e}")

    finally:
        cursor.close()
        connection.close()
        print("Conexão encerrada.")

else:
    print("Não foi possivel conectar ao banco.")