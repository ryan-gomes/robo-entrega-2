"""Soluções da Entrega 2 do Projeto do Robô.

A solução principal usa programação dinâmica com uma tabela preenchida de baixo
para cima e da direita para a esquerda. A recursão pura é mantida apenas como
referência para a validação cruzada exigida pelo enunciado.
"""

from __future__ import annotations

import json
from typing import Any, MutableSequence, Sequence

Mapa = Sequence[Sequence[int | None]]
Numero = int | float


def recursivo(
    mapa: Mapa,
    linha: int = 0,
    coluna: int = 0,
    contador: MutableSequence[int] | None = None,
) -> int | None:
    """Retorna recursivamente o menor custo da posição até a chegada.

    ``None`` representa uma rota impossível. A função não guarda resultados
    anteriores; por isso, ela serve como referência para medir a repetição de
    subproblemas da Entrega 1.
    """
    if not (0 <= linha < len(mapa) and 0 <= coluna < len(mapa[0])):
        return None
    if contador is not None:
        contador[0] += 1

    valor = mapa[linha][coluna]
    if valor is None:
        return None
    if linha == len(mapa) - 1 and coluna == len(mapa[0]) - 1:
        return valor

    custos = (
        recursivo(mapa, linha, coluna + 1, contador),
        recursivo(mapa, linha + 1, coluna, contador),
    )
    possiveis = [custo for custo in custos if custo is not None]
    return None if not possiveis else valor + min(possiveis)


def contar_chamadas(mapa: Mapa) -> tuple[int | None, int]:
    """Executa a recursão e devolve ``(custo, quantidade_de_chamadas)``."""
    contador = [0]
    return recursivo(mapa, contador=contador), contador[0]


def validar_mapa(mapa: Any) -> str | None:
    """Retorna uma mensagem de erro ou ``None`` quando o mapa é válido."""
    if not isinstance(mapa, list) or not mapa:
        return "'custos' deve ser uma lista não vazia."
    if any(not isinstance(linha, list) or not linha for linha in mapa):
        return "'custos' deve conter linhas não vazias."
    largura = len(mapa[0])
    if any(len(linha) != largura for linha in mapa):
        return "todas as linhas de 'custos' devem ter o mesmo tamanho."
    for linha in mapa:
        for valor in linha:
            # bool é subtipo de int em Python e não é um custo válido.
            if valor is not None and (
                isinstance(valor, bool) or not isinstance(valor, int) or valor <= 0
            ):
                return "cada custo deve ser um inteiro positivo ou null."
    return None


def tabela(mapa: Mapa) -> list[list[Numero]]:
    """Preenche a tabela de menores custos de cada casa até a chegada.

    A tabela é calculada de baixo para cima e da direita para a esquerda.
    ``float('inf')`` representa uma casa que não consegue chegar ao destino.
    O mapa deve estar validado antes da chamada.
    """
    altura, largura = len(mapa), len(mapa[0])
    infinito = float("inf")
    custos: list[list[Numero]] = [[infinito] * largura for _ in range(altura)]

    for linha in range(altura - 1, -1, -1):
        for coluna in range(largura - 1, -1, -1):
            valor = mapa[linha][coluna]
            if valor is None:
                continue
            if linha == altura - 1 and coluna == largura - 1:
                custos[linha][coluna] = valor
                continue

            vizinhos = []
            if coluna + 1 < largura:
                vizinhos.append(custos[linha][coluna + 1])
            if linha + 1 < altura:
                vizinhos.append(custos[linha + 1][coluna])
            melhor_vizinho = min(vizinhos, default=infinito)
            if melhor_vizinho != infinito:
                custos[linha][coluna] = valor + melhor_vizinho

    return custos


def tabulado(mapa: Mapa) -> int | None:
    """Retorna o menor custo usando a tabela de programação dinâmica."""
    resultado = tabela(mapa)[0][0]
    return None if resultado == float("inf") else int(resultado)


def reconstruir(custos: Sequence[Sequence[Numero]]) -> list[list[int]]:
    """Reconstrói a rota ótima, preferindo a direita nos empates.

    A própria tabela informa quais vizinhos pertencem a uma solução ótima.
    Assim, não é necessário recalcular o mapa durante a reconstrução.
    """
    if not custos or not custos[0] or custos[0][0] == float("inf"):
        return []

    altura, largura = len(custos), len(custos[0])
    linha = coluna = 0
    caminho = [[linha, coluna]]

    while linha != altura - 1 or coluna != largura - 1:
        atual = custos[linha][coluna]
        direita = custos[linha][coluna + 1] if coluna + 1 < largura else float("inf")
        baixo = custos[linha + 1][coluna] if linha + 1 < altura else float("inf")

        # A direita é examinada primeiro: min preserva o desempate solicitado.
        if direita <= baixo and direita != float("inf"):
            coluna += 1
        elif baixo != float("inf") and baixo < atual:
            linha += 1
        else:
            # Esta situação só ocorre para uma tabela inconsistente.
            return []
        caminho.append([linha, coluna])

    return caminho


def resolver(entrada: str | dict[str, Any]) -> dict[str, Any]:
    """Valida a entrada e devolve status, custo e caminho no contrato oficial."""
    if isinstance(entrada, str):
        try:
            dados = json.loads(entrada)
        except json.JSONDecodeError as erro:
            return {"status": "entrada_invalida", "erro": f"JSON inválido: {erro.msg}."}
    elif isinstance(entrada, dict):
        # Aceitar dict facilita o uso direto em testes Python.
        dados = entrada
    else:
        return {"status": "entrada_invalida", "erro": "a entrada deve ser um texto JSON."}

    if not isinstance(dados, dict) or "custos" not in dados:
        return {"status": "entrada_invalida", "erro": "a entrada deve conter a chave 'custos'."}

    mapa = dados["custos"]
    erro = validar_mapa(mapa)
    if erro is not None:
        return {"status": "entrada_invalida", "erro": erro}

    custos = tabela(mapa)
    if custos[0][0] == float("inf"):
        return {"status": "sem_caminho", "custo": None, "caminho": []}
    return {
        "status": "ok",
        "custo": int(custos[0][0]),
        "caminho": reconstruir(custos),
    }
