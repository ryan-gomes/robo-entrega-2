# Projeto do Robô — Entrega 2

**Integrante:** Ryan Gomes  
**Grupo:** 6  
**Linguagem:** Python 3.10 ou superior

## 1. Objetivo e contrato

O robô percorre uma grade de custos partindo de `[0, 0]` até `[m - 1, n - 1]`. Em cada passo, ele pode ir apenas para a direita ou para baixo. Uma casa com valor `null` é um obstáculo. O custo da rota é a soma de todas as casas visitadas, incluindo a partida e a chegada.

A entrada deve ser um objeto JSON com a chave `custos`. A grade precisa ter linhas não vazias, todas com o mesmo tamanho, e cada casa deve conter um inteiro positivo ou `null`.

A função `resolver(entrada)` retorna o menor custo e a rota. Para uma entrada válida sem rota, retorna `status` igual a `sem_caminho`, custo `null` e caminho vazio. Para uma entrada inválida, retorna `status` igual a `entrada_invalida` e uma mensagem de erro.

Quando duas rotas têm o mesmo custo, o programa prefere a direita no primeiro ponto em que elas diferem.

Para a grade do enunciado, a resposta é:

```json
{
  "status": "ok",
  "custo": 11,
  "caminho": [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2], [3, 2], [3, 3], [3, 4]]
}
```

## 2. Por que programação dinâmica se aplica

O problema possui subproblemas repetidos. Ao procurar uma rota a partir de uma casa, a recursão pode chegar à mesma posição por caminhos diferentes. A partir daquele ponto, o custo mínimo restante é o mesmo, independentemente do caminho usado para chegar até a posição. A recursão pura recalcula esse mesmo valor muitas vezes.

O problema também possui subestrutura ótima. Se uma rota mínima passa pela casa `(i, j)`, o trecho que começa em `(i, j)` precisa ser uma rota mínima entre essa casa e a chegada. Caso existisse um trecho melhor, seria possível substituí-lo e obter uma rota total mais barata.

A programação dinâmica calcula cada subproblema uma vez e guarda o resultado na tabela. A solução principal não usa recursão nem memoização: ela preenche a tabela de forma iterativa.

## 3. As cinco perguntas da programação dinâmica

### 3.1 Estado

A célula `C(i, j)` guarda o menor custo para sair da casa `(i, j)` e chegar à casa final. Se não existir rota a partir dessa casa, o valor guardado é infinito.

O custo da casa atual faz parte de `C(i, j)`. Assim, a célula da chegada guarda o custo da própria chegada.

### 3.2 Recorrência

Para uma casa livre que não seja a chegada, o robô só pode seguir para a direita ou para baixo:

```text
C(i, j) = mapa(i, j) + min(C(i, j + 1), C(i + 1, j))
```

Entradas que estão fora da grade são tratadas como impossíveis. Se os dois vizinhos forem impossíveis, a casa também recebe infinito.

### 3.3 Casos base

Os casos conhecidos diretamente são:

- chegada: `C(m - 1, n - 1)` recebe o custo da própria casa;
- obstáculo: recebe infinito;
- posição fora da grade: é considerada infinita quando consultada;
- casa livre sem continuação possível: recebe infinito.

A posição inicial será inalcançável quando `C(0, 0)` for infinito.

### 3.4 Ordem de preenchimento

A tabela é percorrida de baixo para cima e da direita para a esquerda:

```text
para i de m - 1 até 0:
    para j de n - 1 até 0:
        calcular C(i, j)
```

Essa ordem é necessária porque `C(i, j)` depende da célula abaixo e da célula à direita. Quando a célula atual é calculada, essas duas células já estão prontas.

### 3.5 Reconstrução

A reconstrução começa em `[0, 0]`. Em cada posição, ela verifica a célula à direita e a célula abaixo. A próxima posição precisa ser finita e pertencer a uma continuação ótima.

A direita é examinada primeiro. Quando as duas opções têm o mesmo valor, ela é escolhida. O processo termina ao chegar em `[m - 1, n - 1]`. Se a célula inicial for infinita, a função retorna uma lista vazia.

## 4. Tabela da grade de exemplo

Para a grade da Entrega 1,

```text
2  1  9  9  9
3  X  1  1  9
1  1  1  X  2
9  9  1  1  1
```

a tabela completa é:

```text
11   15   14   22   21
 9  inf    5   13   12
 6    5    4  inf    3
21   12    3    2    1
```

Por exemplo, na casa `(1, 2)`, o custo da própria casa é `1`. A continuação pela direita usa `C(1, 3) = 13`, enquanto a continuação para baixo usa `C(2, 2) = 4`. A tabela compara o custo do restante da rota e escolhe a direção para baixo, produzindo `1 + 4 = 5`.

A regra gulosa olha somente para os custos imediatos dos vizinhos. Ela não enxerga que uma escolha aparentemente barata pode levar a um trecho caro ou sem saída. A tabela já contém o melhor custo de cada continuação até a chegada.

## 5. Implementação

O projeto está organizado da seguinte forma:

- `src/robo/solucao.py`: validação, recursão de referência, tabela, solução tabulada, reconstrução e contrato;
- `src/robo/cli.py`: leitura de arquivo JSON ou da entrada padrão;
- `tests/test_solucao.py`: testes obrigatórios, testes próprios, desempates e validação cruzada;
- `scripts/medir.py`: medições comparativas;
- `exemplos/`: entradas JSON de demonstração.

As funções principais são:

```python
def tabela(mapa):
    ...

def tabulado(mapa):
    ...

def reconstruir(custos):
    ...

def resolver(entrada):
    ...
```

A função `recursivo` também permanece no projeto para reproduzir a solução da Entrega 1 durante a validação cruzada. Ela não guarda resultados anteriores.

## 6. Testes e validação

Os testes verificam o contrato completo, incluindo o caminho. Foram incluídos os casos obrigatórios de grade `1 × 1`, linhas e colunas únicas, empate, obstáculos, ausência de caminho e entradas inválidas.

Também foram adicionados dois casos de desempate exigidos pelo enunciado:

```text
[[1, 1], [1, 1]]
→ [[0, 0], [0, 1], [1, 1]]
```

```text
[[1, 1, 1], [1, 1, 1]]
→ [[0, 0], [0, 1], [0, 2], [1, 2]]
```

A validação cruzada gera 50 grades aleatórias pequenas, com obstáculos e semente fixa `20261211`. Para cada uma, o custo da tabela é comparado com o custo da recursão pura. O caminho também é verificado: ele precisa começar na origem, terminar no destino, conter apenas movimentos permitidos, evitar obstáculos e somar exatamente o custo retornado.

A execução final produziu:

```text
Ran 9 tests in 0.122s

OK
```

## 7. Complexidade

Há `m × n` células. Cada célula consulta no máximo dois vizinhos e executa trabalho constante. Portanto, o tempo da tabela é:

```text
O(m × n)
```

A matriz completa ocupa uma posição para cada célula. Portanto, a memória usada é:

```text
O(m × n)
```

A reconstrução percorre no máximo `m + n - 1` posições. Seu tempo é `O(m + n)` e a lista do caminho também usa `O(m + n)` memória.

## 8. Medição do trabalho

As medições foram obtidas com `scripts/medir.py` em grades preenchidas com custo `1`.

| Grade | Chamadas da recursão | Tempo recursão (s) | Células da tabela | Tempo tabela (s) |
|---:|---:|---:|---:|---:|
| 2 × 3 | 9 | 0,000013202 | 6 | 0,000015352 |
| 3 × 3 | 19 | 0,000014974 | 9 | 0,000010502 |
| 6 × 6 | 923 | 0,000611284 | 36 | 0,000029808 |
| 10 × 10 | 184.755 | 0,121146011 | 100 | 0,000085011 |
| 1 × 10 | 10 | 0,000009345 | 10 | 0,000008549 |
| 20 × 20 | — | — | 400 | 0,000305108 |
| 50 × 50 | — | — | 2.500 | 0,001841210 |
| 200 × 200 | — | — | 40.000 | 0,029529969 |

A recursão pura expande duas possibilidades em grande parte das casas. Em grades quadradas, os mesmos subproblemas aparecem em muitos ramos, e o número de chamadas cresce rapidamente. A tabela evita essa repetição e calcula cada célula uma única vez.

Na grade `1 × 10`, existe apenas um movimento possível em cada etapa. Por isso, não há ramificação combinatória e a recursão faz somente 10 chamadas. Nesse formato, a diferença entre as estratégias desaparece.

A recursão não foi executada nas grades `20 × 20`, `50 × 50` e `200 × 200`, pois os números de chamadas seriam impraticáveis. A tabela processou as três grades de forma linear no número de células.

## 9. Execução

Para instalar o projeto:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

Para executar os testes:

```bash
python -m unittest discover -s tests -v
```

Para executar as medições:

```bash
python scripts/medir.py
```

Para resolver um arquivo JSON:

```bash
python -m robo.cli exemplos/mapa_exemplo.json
```

## 10. Conclusão

A Entrega 2 substitui o cálculo repetido da recursão pura por uma tabela bottom-up. A tabela encontra o custo ótimo em `O(m × n)`, permite reconstruir a rota e implementa o desempate pela direita. Os testes confirmam o contrato, os casos de borda e a equivalência com a solução recursiva em 50 grades aleatórias.
