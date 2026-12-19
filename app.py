"""Laboratório local didático de autenticação com SQLite."""

import sqlite3


def criar_banco_memoria() -> sqlite3.Connection:
    """Cria banco SQLite em memória com usuário fictício."""
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios VALUES ('aluno_demo', 'senha_lab')")
    return conexao


def login_vulneravel(usuario: str, senha: str) -> bool:
    """Exemplo didático inseguro (concatenação de strings - não usar)."""
    conexao = criar_banco_memoria()
    consulta = (
        f"SELECT 1 FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    )
    return conexao.execute(consulta).fetchone() is not None


def login_seguro(usuario: str, senha: str) -> bool:
    """Versão corrigida com consulta parametrizada."""
    conexao = criar_banco_memoria()
    consulta = "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ?"
    return conexao.execute(consulta, (usuario, senha)).fetchone() is not None


if __name__ == "__main__":
    print("Teste seguro (válido):", login_seguro("aluno_demo", "senha_lab"))
    print("Teste seguro (inválido):", login_seguro("aluno_demo", "errada"))
