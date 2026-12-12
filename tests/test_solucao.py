import json
import sys
import unittest
from pathlib import Path

# Permite executar os testes diretamente na raiz, antes de uma instalação local.
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from robo.solucao import reconstruir, resolver, tabela, tabulado


class TestResolver(unittest.TestCase):
    def assert_resultado(self, custos, esperado):
        self.assertEqual(resolver(json.dumps({"custos": custos})), esperado)

    def test_casos_basicos(self):
        self.assert_resultado([[7]], {"status": "ok", "custo": 7, "caminho": [[0, 0]]})
        self.assert_resultado(
            [[1, 1], [1, 1]],
            {"status": "ok", "custo": 3, "caminho": [[0, 0], [0, 1], [1, 1]]},
        )
        self.assert_resultado(
            [[None]],
            {"status": "sem_caminho", "custo": None, "caminho": []},
        )

    def test_grade_do_exemplo(self):
        mapa = [[2, 1, 9, 9, 9], [3, None, 1, 1, 9], [1, 1, 1, None, 2], [9, 9, 1, 1, 1]]
        esperado = [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2], [3, 2], [3, 3], [3, 4]]
        resultado = resolver({"custos": mapa})
        self.assertEqual(resultado, {"status": "ok", "custo": 11, "caminho": esperado})

    def test_entrada_invalida(self):
        self.assertEqual(resolver({"custos": [[1], [2, 3]]})["status"], "entrada_invalida")
        self.assertEqual(resolver({"custos": [[True, 1]]})["status"], "entrada_invalida")
        self.assertEqual(resolver("{\"custos\": [") ["status"], "entrada_invalida")


class TestTabela(unittest.TestCase):
    def test_tabela_e_tabulado(self):
        mapa = [[1, 2, 3], [1, 1, 1]]
        self.assertEqual(tabulado(mapa), 4)
        self.assertEqual(tabela(mapa), [[4, 4, 4], [3, 2, 1]])

    def test_reconstruir_sem_rota(self):
        self.assertEqual(reconstruir([[float("inf")]]), [])


if __name__ == "__main__":
    unittest.main()
