import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("lab.db")


def init_db():
    with sqlite3.connect(DB_PATH) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT NOT NULL,
                password TEXT NOT NULL
            )
        """)

        connection.execute("""
            INSERT OR IGNORE INTO users (id, username, password)
            VALUES (1, 'admin', 'senha123')
        """)


def login(username, password):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ? AND password = ?",
        (username, password)
    )

    result = cursor.fetchone()
    connection.close()

    return result is not None

if __name__ == "__main__":
    init_db()

    print("=== LABORATORIO SQL INJECTION ===")
    print("Usuario de teste: admin")
    print("Senha de teste: senha123")

    username = input("\nUsuario: ")
    password = input("Senha: ")

    if login(username, password):
        print("\n[+] Login realizado!")
    else:
        print("\n[-] Credenciais invalidas.")
