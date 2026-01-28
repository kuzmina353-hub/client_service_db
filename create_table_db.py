import psycopg

host = 'localhost'
port = 5432
user = 'postgres'
password = 'postgres'
"""
try:
    with psycopg.connect(host=host, port=port, user=user, password=password) as conn:
        conn.autocommit = True
        #conn.execute('DROP DATABASE client_service_2;')
        cursor = conn.execute("CREATE DATABASE client_service_2 WITH ENCODING 'utf8';")
        cursor.close()
except psycopg.OperationalError:
    print("Database already exists")
"""
def create_table(db_name:str, request:str):
    try:
        with psycopg.connect(host='localhost', port=5432, user='postgres', password='postgres', dbname = db_name) as conn:
            conn.execute(request)
            conn.commit()
    except BaseException as e:
        print(e)

create_table('client_service_2',
    """
    CREATE TABLE client
    (
        id SERIAL PRIMARY KEY,
        surname VARCHAR(50) NOT NULL,
        name VARCHAR(50) NOT NULL,
        patronymic VARCHAR(50),
        email VARCHAR(50) UNIQUE NOT NULL,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    """
)

create_table('client_service_2',"""
CREATE TABLE phone
    (
    id SERIAL PRIMARY KEY,
    phone VARCHAR(50) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    client_id INTEGER REFERENCES client(id) ON DELETE CASCADE
    );
    """
)

create_table(
    'client_service_2',
    """
    CREATE TABLE address
    (
        id SERIAL,
        country VARCHAR(100) NOT NULL,
        region VARCHAR(100) NOT NULL, 
        area VARCHAR(100) NOT NULL,
        city VARCHAR(100) NOT NULL,
        street VARCHAR(150) NOT NULL,
        building VARCHAR(20) NOT NULL,
        apartment VARCHAR(20) NOT NULL,
        entrance VARCHAR(20) NOT NULL,
        room VARCHAR(20) NOT NULL, 
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        client_id INTEGER NOT NULL,
        
        CONSTRAINT pk_client_id PRIMARY KEY (id),
        CONSTRAINT uk_client_id UNIQUE (client_id),
        CONSTRAINT fk_address_client
            FOREIGN KEY (client_id) 
                REFERENCES client (id) 
                ON DELETE CASCADE
    );
    """
)


create_table(
    'client_service_2',
    """
    CREATE TABLE account 
    (
        id BIGSERIAL PRIMARY KEY,
        amount NUMERIC(15,2) DEFAULT 0,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        currency_id INTEGER NOT NULL,
        
        CONSTRAINT fk_account_currency
            FOREIGN KEY (currency_id)
                REFERENCES currency(id)
    );
    """
)

create_table(
    'client_service_2',
    """
    CREATE TABLE client_account 
    (
      client_id INTEGER NOT NULL,
      account_id INTEGER NOT NULL,
      
      PRIMARY KEY(client_id, account_id), 
      CONSTRAINT fk_ca_client
            FOREIGN KEY (client_id) 
                REFERENCES client (id) 
                ON DELETE CASCADE,
      CONSTRAINT fk_ca_account
            FOREIGN KEY (account_id) 
                REFERENCES account (id) 
                ON DELETE CASCADE          
    );
    """
)

create_table(
    'client_service_2',
    """
    CREATE TABLE currency
    (
        id SERIAL PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    """
)

create_table(
    'client_service_2',
    """
    CREATE TABLE role
    (
        id SERIAL PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    """
)

create_table(
    'client_service_2',
    """
    CREATE TABLE status
    (
        id SERIAL PRIMARY KEY,
        name VARCHAR(50) NOT NULL,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
    );
    """
)

create_table(
    'client_service_2',
    """
    CREATE TABLE "user"
    (
        id SERIAL PRIMARY KEY,
        login VARCHAR(50) UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
        role_id INTEGER NOT NULL,
        status_id INTEGER NOT NULL,

        CONSTRAINT fk_user_role
            FOREIGN KEY (role_id)
                REFERENCES role(id),

        CONSTRAINT fk_user_status
            FOREIGN KEY (status_id)
                REFERENCES status(id)
    );
    """
)
