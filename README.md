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

## Organização

- `src/robo/solucao.py`: validação, tabela bottom-up, solução tabulada, reconstrução e contrato público;
- `src/robo/cli.py`: interface de linha de comando;
- `tests/`: testes obrigatórios, casos próprios e validação cruzada;
- `exemplos/`: entradas JSON de demonstração;
- `docs/`: relatório e materiais explicativos.

A tabela é preenchida de baixo para cima e da direita para a esquerda. Quando duas rotas ótimas têm o mesmo custo, a reconstrução escolhe a direita.
