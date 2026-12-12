# Projeto do Robô — Entrega 2

Implementação individual em Python do problema de encontrar a rota de menor custo em uma grade. Nesta etapa, a solução usa programação dinâmica com tabela, reconstrói a rota ótima e compara o trabalho com a recursão pura da Entrega 1.

## Requisitos

- Python 3.10 ou superior;
- nenhuma dependência externa para executar a solução e os testes.

## Instalação local

Na raiz do projeto, recomenda-se criar um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

## Uso

A aplicação recebe um arquivo JSON ou lê JSON pela entrada padrão:

```bash
python -m robo.cli exemplos/mapa_exemplo.json
cat exemplos/mapa_exemplo.json | python -m robo.cli
```

A saída da Entrega 2 inclui o custo e a lista de coordenadas do caminho.

## Testes

```bash
python -m unittest discover -s tests -v
```

Os testes cobrem os casos obrigatórios, desempates pela direita, obstáculos, ausência de caminho, entradas inválidas, 50 grades aleatórias com semente fixa e a comparação com a recursão da Entrega 1.

## Medições

O script de medições reproduz as comparações da atividade:

```bash
python scripts/medir.py
```

Ele mede as chamadas da recursão nas grades viáveis, as células processadas pela tabela e o tempo de cada abordagem. A recursão não é executada nas grades grandes, pois a quantidade de chamadas cresce de forma combinatória.

## Relatório e entregáveis

- `docs/relatorio.md`: fonte editável do relatório;
- `docs/entrega2_grupo06.pdf`: relatório final em PDF;
- `entrega2_grupo06.zip`: pacote com fontes, testes, exemplos e relatório.

## Organização

- `src/robo/solucao.py`: validação, tabela bottom-up, `tabulado`, `reconstruir`, `resolver` e recursão de referência;
- `src/robo/cli.py`: interface de linha de comando;
- `tests/`: testes obrigatórios, casos próprios e validação cruzada;
- `scripts/medir.py`: comparação experimental entre recursão e tabela;
- `exemplos/`: entradas JSON de demonstração;
- `docs/`: relatório em Markdown e PDF;
- `CONTRIBUTING.md`: convenções de versionamento e contribuição.

A tabela é preenchida de baixo para cima e da direita para a esquerda. Quando duas rotas ótimas têm o mesmo custo, a reconstrução escolhe a direita. A solução usa `O(m × n)` tempo e `O(m × n)` memória para a tabela.
