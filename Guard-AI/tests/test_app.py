import os
import sqlite3
import tempfile
import unittest

from agent.app import fazer_login


class FazerLoginTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_cwd = os.getcwd()
        os.chdir(self.temp_dir.name)

        conexao = sqlite3.connect("banco_de_dados.db")
        try:
            conexao.execute(
                "CREATE TABLE usuarios (username TEXT, password TEXT)"
            )
            conexao.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("ana", "senha-correta"),
            )
            conexao.commit()
        finally:
            conexao.close()

    def tearDown(self):
        os.chdir(self.original_cwd)
        self.temp_dir.cleanup()

    def test_login_valido_e_permitido(self):
        self.assertEqual(
            fazer_login("ana", "senha-correta"), "Acesso Permitido!"
        )

    def test_entrada_com_sql_nao_burla_autenticacao(self):
        self.assertEqual(
            fazer_login("' OR '1'='1' -- ", "qualquer-coisa"),
            "Acesso Negado.",
        )


if __name__ == "__main__":
    unittest.main()
