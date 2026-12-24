import psycopg2
from getpass import getpass

try:

    connection = psycopg2.connect(
        host="localhost",
        port="5432",
        database="dataflow_db",
        user="postgres",
        password=getpass("PostgreSQL password: ")
    )

    print("Connection successful!")

    cursor = connection.cursor()

    cursor.execute("SELECT version();")

    version = cursor.fetchone()

    print("PostgreSQL version:")
    print(version[0])

    cursor.close()
    connection.close()

    print("Connection closed.")

except Exception as error:

    print("Connection failed:")
    print(error)