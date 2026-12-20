import sqlite3
from contextlib import closing


def fazer_login(usuario, senha):
    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT 1 FROM usuarios WHERE username = ? AND password = ?",
            (usuario, senha),
        )
        resultado = cursor.fetchone()

    return "Acesso Permitido!" if resultado else "Acesso Negado."