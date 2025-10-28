"""
To connect to the SQLite database,
we use the sqlite3 module and the Path object from pathlib
to define the database path.

In addition, we define the ROOT_PATH variable to store
the project's root path, making it easier to locate the file,
and we installed the SQLITE VIEWER extension to facilitate viewing
the database directly in VS Code.
"""

import sqlite3
from pathlib import Path

ROOT_PATH = Path(__file__).parent

connection = sqlite3.connect(ROOT_PATH / 'my_database.db')
cursor = connection.cursor()

def criar_tabela(conection, cursor):
    cursor.execute(
        'CREATE TABLE clientes (id INTEGER PRIMARY KEY AUTOINCREMENT, ' \
        'nome VARCHAR(100), email VARCHAR(150))'
        )
    conection.commit()

def insert_record(connection, cursor, nome, email):
    data = (nome, email)
    cursor.execute('INSERT INTO clientes (nome, email) VALUES (?,?);', data)
    connection.commit()

def update_record(connection, cursor, id, nome, email):
    data = (nome, email, id)
    cursor.execute('UPDATE clientes SET nome = ?, email = ? WHERE id = ?;', data)
    connection.commit()

def delete_record(connection, cursor, id):
    data = (id,)
    cursor.execute('DELETE FROM clientes WHERE id = ?;', data)
    connection.commit()

def insert_multiple_records(connection, cursor, list_of_tuples):
    cursor.executemany(
        'INSERT INTO clientes (nome, email) VALUES (?,?);', list_of_tuples
        )
    connection.commit()

list_of_tuples = [
    ('Pedro', 'pedro@gmail.com'),
    ('Maria', 'maria@gmail.com'),
    ('João', 'joao@gmail.com'),
]

criar_tabela(connection, cursor) 

insert_record(connection, cursor, 'Leandro', 'leandro@gmail.com') 

update_record(connection, cursor, 1, 'Leandro Gois', 'leandro@gmail.com')
              
#delete_record(connection, cursor, 1)

insert_multiple_records(connection, cursor, list_of_tuples)

def read_all_records(cursor):
    cursor.execute('SELECT * FROM clientes;')
    return cursor.fetchall()
records = read_all_records(cursor)
for record_all in records:
    print(record_all)   

def read_record_by_id(cursor, id):
    cursor.execute('SELECT * FROM clientes WHERE id=?;', (id,))
    return cursor.fetchone()    
record = read_record_by_id(cursor, 8)
print(record)




