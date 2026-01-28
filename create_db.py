import psycopg

host = 'localhost'
port = '5432'
user = 'postgres'
password = 'postgres'

try:
    with psycopg.connect(host=host, port=port, user=user, password=password) as conn:
        conn.autocommit = True
        #conn.execute('DROP DATABASE client_service_2;')
        cursor = conn.execute("CREATE DATABASE client_service_2 WITH ENCODING 'utf8';")
        cursor.close()
except psycopg.OperationalError:
    print("Database already exists")