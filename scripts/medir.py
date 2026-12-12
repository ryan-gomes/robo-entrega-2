"""Mede o trabalho da recursão pura e da tabela da Entrega 2.

A recursão não é executada nas grades grandes, pois seu crescimento
combinatório torna essas medições impraticáveis. Nesses casos, a quantidade de
células da tabela continua sendo calculada exatamente.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

# Permite executar o script diretamente a partir da raiz do projeto.
sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from robo.solucao import contar_chamadas, tabela


TAMANHOS = ((2, 3), (3, 3), (6, 6), (10, 10), (1, 10), (20, 20), (50, 50), (200, 200))
# Até 10 x 10 reproduz as medições pedidas sem tornar o script inviável.
TAMANHO_MAXIMO_RECURSAO = 10 * 10


def medir_tabela(mapa: list[list[int]]) -> tuple[int, float]:
    inicio = time.perf_counter()
    resultado = tabela(mapa)
    tempo = time.perf_counter() - inicio
    celulas = sum(1 for linha in resultado for valor in linha if valor != float("inf"))
    return celulas, tempo


def main() -> None:
    print("| Grade | Chamadas (recursão) | Tempo recursão (s) | Células (tabela) | Tempo tabela (s) |")
    print("|---:|---:|---:|---:|---:|")
    for altura, largura in TAMANHOS:
        mapa = [[1] * largura for _ in range(altura)]
        if altura * largura <= TAMANHO_MAXIMO_RECURSAO:
            inicio = time.perf_counter()
            _, chamadas = contar_chamadas(mapa)
            tempo_recursao = time.perf_counter() - inicio
            chamadas_texto = str(chamadas)
            tempo_recursao_texto = f"{tempo_recursao:.9f}"
        else:
            chamadas_texto = "—"
            tempo_recursao_texto = "—"

        celulas, tempo_tabela = medir_tabela(mapa)
        print(
            f"| {altura} × {largura} | {chamadas_texto} | "
            f"{tempo_recursao_texto} | {celulas} | {tempo_tabela:.9f} |"
        )


if __name__ == "__main__":
    main()
