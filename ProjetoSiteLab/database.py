import sqlite3
import os

DB_NAME = 'database.db'

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Tabela de Utilizadores
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    
    # Tabela de Cães atualizada com as novas características
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS dogs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT,
            location TEXT NOT NULL,
            photo TEXT NOT NULL,
            urgency TEXT NOT NULL,
            size TEXT,
            aggressive TEXT,
            injured TEXT,
            collar TEXT
        )
    ''')
    
    # Insere utilizadores de teste se a tabela estiver vazia
    cursor.execute('SELECT COUNT(*) FROM users')
    if cursor.fetchone()[0] == 0:
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', ('admin', '12345'))
        cursor.execute('INSERT INTO users (username, password) VALUES (?, ?)', ('resgatador', 'dog123'))
    
    conn.commit()
    conn.close()