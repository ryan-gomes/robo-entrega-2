import json
import random
import sys
import unittest
from pathlib import Path

# Permite executar os testes diretamente na raiz, antes de uma instalação local.
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from robo.solucao import contar_chamadas, recursivo, resolver, tabela, tabulado


class TestResolver(unittest.TestCase):
    def assert_resultado(self, custos, esperado):
        self.assertEqual(resolver(json.dumps({"custos": custos})), esperado)

    def test_casos_obrigatorios_da_entrega_1(self):
        self.assert_resultado([[7]], {"status": "ok", "custo": 7, "caminho": [[0, 0]]})
        self.assert_resultado([[1, 2, 3]], {"status": "ok", "custo": 6, "caminho": [[0, 0], [0, 1], [0, 2]]})
        self.assert_resultado([[1], [2], [3]], {"status": "ok", "custo": 6, "caminho": [[0, 0], [1, 0], [2, 0]]})
        self.assert_resultado(
            [[1, 1, 1], [1, 1, 1]],
            {"status": "ok", "custo": 4, "caminho": [[0, 0], [0, 1], [0, 2], [1, 2]]},
        )
        self.assert_resultado(
            [[2, 1, 9, 9, 9], [3, None, 1, 1, 9], [1, 1, 1, None, 2], [9, 9, 1, 1, 1]],
            {
                "status": "ok",
                "custo": 11,
                "caminho": [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2], [3, 2], [3, 3], [3, 4]],
            },
        )
        self.assert_resultado(
            [[1, 1, None], [2, None, 1], [1, 1, 1]],
            {"status": "ok", "custo": 6, "caminho": [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2]]},
        )

    def test_sem_caminho(self):
        for mapa in (
            [[None]],
            [[None, 1], [1, 1]],
            [[1, 1], [1, None]],
            [[1, None], [None, 1]],
        ):
            self.assert_resultado(mapa, {"status": "sem_caminho", "custo": None, "caminho": []})

    def test_desempate_prefere_a_direita(self):
        self.assert_resultado(
            [[1, 1], [1, 1]],
            {"status": "ok", "custo": 3, "caminho": [[0, 0], [0, 1], [1, 1]]},
        )
        self.assert_resultado(
            [[1, 1, 1], [1, 1, 1]],
            {"status": "ok", "custo": 4, "caminho": [[0, 0], [0, 1], [0, 2], [1, 2]]},
        )

    def test_casos_criados_pelo_grupo(self):
        self.assert_resultado(
            [[4, None, 2], [1, 1, 1]],
            {"status": "ok", "custo": 7, "caminho": [[0, 0], [1, 0], [1, 1], [1, 2]]},
        )
        self.assert_resultado(
            [[5, 1], [None, 2], [1, 1]],
            {"status": "ok", "custo": 9, "caminho": [[0, 0], [0, 1], [1, 1], [2, 1]]},
        )
        self.assert_resultado(
            [[1, None, 1], [1, 1, 1], [1, None, 1]],
            {"status": "ok", "custo": 5, "caminho": [[0, 0], [1, 0], [1, 1], [1, 2], [2, 2]]},
        )

    def test_casos_invalidos(self):
        entradas = (
            {"custos": []},
            {"custos": [[]]},
            {"custos": [[1, 2], [3]]},
            {"custos": [[True, 1]]},
            {"custos": [["1", 1]]},
            {"custos": [[1.5, 1]]},
            {"custos": [[0, 1]]},
            {"custos": [[-1, 1]]},
            {"matriz": [[1]]},
        )
        for entrada in entradas:
            self.assertEqual(resolver(json.dumps(entrada))["status"], "entrada_invalida")
        self.assertEqual(resolver('{"custos": [[1, 2]') ["status"], "entrada_invalida")
        self.assertEqual(resolver([[1]])["status"], "entrada_invalida")


class TestTabela(unittest.TestCase):
    def test_tabela_do_exemplo_da_entrega_1(self):
        mapa = [[2, 1, 9, 9, 9], [3, None, 1, 1, 9], [1, 1, 1, None, 2], [9, 9, 1, 1, 1]]
        esperado = [
            [11, 15, 14, 22, 21],
            [9, float("inf"), 5, 13, 12],
            [6, 5, 4, float("inf"), 3],
            [21, 12, 3, 2, 1],
        ]
        self.assertEqual(tabela(mapa), esperado)
        self.assertEqual(tabulado(mapa), 11)

    def test_tabela_e_tabulado(self):
        mapa = [[1, 2, 3], [1, 1, 1]]
        self.assertEqual(tabulado(mapa), 4)
        self.assertEqual(tabela(mapa), [[4, 4, 4], [3, 2, 1]])


class TestValidacaoCruzada(unittest.TestCase):
    @staticmethod
    def validar_caminho(mapa, caminho, custo):
        if custo is None:
            return caminho == []
        if not caminho or caminho[0] != [0, 0] or caminho[-1] != [len(mapa) - 1, len(mapa[0]) - 1]:
            return False
        soma = 0
        for atual, proxima in zip(caminho, caminho[1:]):
            linha, coluna = atual
            proxima_linha, proxima_coluna = proxima
            if mapa[linha][coluna] is None:
                return False
            if (proxima_linha, proxima_coluna) not in ((linha, coluna + 1), (linha + 1, coluna)):
                return False
            soma += mapa[linha][coluna]
        soma += mapa[caminho[-1][0]][caminho[-1][1]]
        return soma == custo and all(mapa[linha][coluna] is not None for linha, coluna in caminho)

    def test_cinquenta_grades_aleatorias_com_semente_fixa(self):
        gerador = random.Random(20261211)
        for _ in range(50):
            altura = gerador.randint(1, 5)
            largura = gerador.randint(1, 5)
            mapa = [
                [None if gerador.random() < 0.25 else gerador.randint(1, 9) for _ in range(largura)]
                for _ in range(altura)
            ]
            mapa[0][0] = gerador.randint(1, 9)
            mapa[-1][-1] = gerador.randint(1, 9)
            esperado = recursivo(mapa)
            resultado = resolver({"custos": mapa})
            self.assertEqual(tabulado(mapa), esperado)
            self.assertEqual(resultado["custo"], esperado)
            self.assertTrue(self.validar_caminho(mapa, resultado["caminho"], esperado))

    def test_contagens_conhecidas_da_recursao(self):
        casos = (
            ([[1] * 3 for _ in range(2)], 9),
            ([[1] * 3 for _ in range(3)], 19),
            ([[1] * 6 for _ in range(6)], 923),
            ([[1] * 10 for _ in range(10)], 184755),
            ([[1] * 10], 10),
        )
        for mapa, chamadas in casos:
            _, quantidade = contar_chamadas(mapa)
            self.assertEqual(quantidade, chamadas)


if __name__ == "__main__":
    unittest.main()
