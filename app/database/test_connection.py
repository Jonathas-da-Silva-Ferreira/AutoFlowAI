from app.database.connection import create_connection

connection = create_connection()

if connection:
    cursor = connection.cursor()

    cursor.execute("""
        SELECT DATABASE(), @@hostname, @@port, VERSION()
    """)

    print("\nInformações do MySQL:")
    print(cursor.fetchone())

    cursor.execute("SHOW TABLES")

    print("\nTabelas encontradas:")
    print(cursor.fetchall())

    cursor.close()
    connection.close()

    print("\nConexão encerrada.")