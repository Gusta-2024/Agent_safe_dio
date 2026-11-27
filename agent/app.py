import sqlite3

def login(username, password):
    conexao = sqlite3.connect('banco_de_dados.db')
    cursor = conexao.cursor()

    query = "SELECT * FROM usuarios WHERE username = ? AND password = ?"

    cursor.execute(query, (username, password_hash))
    resultado = cursor.fetchone()
    conexao.close()

    if resultado:
        return "Acesso permitido"
    else:
        return "Acesso negado"
    