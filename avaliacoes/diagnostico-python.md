![Cabeçalho](../imagens/cabecalho.png)

# Diagnóstico de Python: a equipa do treinador

Este diagnóstico é uma revisão opcional do Python do 10.º ano, para fazeres por tua conta, quando quiseres. Não é recolhido nem tem nota: serve para veres o que ainda dominas e o que te convém rever. Os exemplos são os Pokémon de um treinador: uns estão aptos para lutar, e outros estão KO. O `id` de cada um é o número que o treinador lhe deu.

Podes consultar os guias do 10.º e correr o código no teu computador. Não peças a solução a um assistente de inteligência artificial, porque o objetivo é veres o teu próprio raciocínio. Escreve o código de cada parte num ficheiro teu, como `parte_a.py`, e as respostas por palavras num só ficheiro, o `respostas.md`. Quando uma pergunta começa por "Sem correres o programa", pensa na resposta de cabeça e só depois corre. Se não te lembrares de como se escreve alguma coisa em Python, explica em português o que querias fazer. Se não terminares uma parte, escreve no `respostas.md` o passo em que paraste.

## Parte A: ler e explicar

```python
"""Mostra os identificadores dos Pokémon aptos para lutar."""
pokemons = [
    {"id": 1, "nome": "Pikachu", "estado": "apto"},
    {"id": 2, "nome": "Charmander", "estado": "KO"},
    {"id": 3, "nome": "Squirtle", "estado": "apto"},
]


def ids_aptos(registos):
    """Devolve os identificadores dos Pokémon que estão aptos."""
    return [pokemon["id"] for pokemon in registos if pokemon["estado"] == "apto"]


resultado = ids_aptos(pokemons)
print(resultado)
```

1. Sem correres o programa, pensa no que ele escreve e no tipo de `pokemons`, `pokemons[0]`, `pokemons[0]["id"]` e `resultado`. Depois corre-o e confirma a saída, e os tipos com `type()`.
2. Identifica o parâmetro, o argumento da chamada e o valor de retorno. Depois explica, na comprehension, que parte filtra os Pokémon e que parte os transforma.
3. A função altera a lista `pokemons`? Justifica. Depois reescreve o corpo da função com um ciclo `for` em vez da comprehension, com o mesmo resultado.

## Parte B: encontrar e corrigir um erro

A função seguinte devia devolver quantos Pokémon estão aptos, mas o programa mostra valores inesperados.

```python
"""Exemplo com um erro de propósito, para encontrares e corrigires."""
total = 99


def contar_aptos(registos):
    """Devolve quantos Pokémon da lista estão aptos."""
    total = 0
    for pokemon in registos:
        if pokemon["estado"] == "apto":
            total += 1
    print(total)


pokemons = [{"estado": "apto"}, {"estado": "KO"}]
resultado = contar_aptos(pokemons)
print(resultado, total)
```

1. Sem correres o programa, pensa nas duas linhas que ele escreve, e depois confirma. Explica se o `total` de fora da função e o `total` de dentro dela são a mesma variável.
2. Corrige a função para que devolva a contagem e não mostre nada no ecrã. Explica a diferença entre `print` e `return`.
3. Diz o que devolve a função corrigida quando recebe uma lista vazia, e escreve um `assert` que confirme esse resultado.

## Parte C: escrever uma função

Escreve a função `selecionar_por_estado(registos, estado)`, que devolve uma lista nova com os identificadores dos Pokémon cujo estado é igual ao parâmetro `estado`. A função não deve alterar `registos`. Acrescenta uma docstring curta a dizer para que serve a função.

O parâmetro `registos` é sempre uma lista de dicionários. Cada dicionário tem uma chave `"id"`, com um número inteiro, e uma chave `"estado"`, com um texto. Não precisas de verificar dados que não sejam assim.

Mostra o resultado em três casos: uma lista com dois Pokémon aptos, uma lista sem nenhum Pokémon no estado que procuras e uma lista vazia. Explica porque escolheste um ciclo ou uma comprehension.

## Parte D: ficheiro, JSON e erros

A função seguinte devia ler uma lista de Pokémon guardada num ficheiro JSON.

```python
"""Exemplo com erros de propósito, para encontrares e corrigires."""
import json


def carregar(caminho):
    """Devolve a lista de Pokémon guardada no ficheiro JSON indicado."""
    try:
        with open(caminho, encoding="utf-8") as ficheiro:
            return json.loads(ficheiro)
    except Exception:
        return []
```

Para experimentares a função, cria três ficheiros na pasta do teu programa, e corre-o a partir dela:

- `equipa.json`, um ficheiro válido, com `[{"id": 1, "estado": "apto"}]`;
- `sem_lista.json`, com JSON válido que não é uma lista, `{}`;
- `estragado.json`, com JSON mal formado, só com `[`.

1. Explica porque é que `json.loads(ficheiro)` não é a chamada certa, e indica que função do módulo `json` lê diretamente um ficheiro aberto. Para veres o erro, tira o `try` e o `except`, corre `carregar` com o `equipa.json` e lê a última linha da mensagem.
2. Explica porque é que devolver `[]` em qualquer falha esconde informação a quem chama a função.
3. Corrige a função `carregar`, de forma que os erros cheguem a quem a chama. Deve devolver a lista lida do ficheiro e, se o valor guardado no JSON não for uma lista, deve lançar `ValueError`. Não precisas de verificar os campos de cada Pokémon. Lançar um erro é do tema 04 deste ano: [raise: uma recusa que não se pode ignorar](../01-python-avancado/04-excecoes-depuracao-e-logging.md#raise-uma-recusa-que-não-se-pode-ignorar).
4. Escreve o código que chama `carregar` e trata três erros, com uma mensagem diferente para cada um. O primeiro é o `OSError`, quando o ficheiro não se consegue ler (o `FileNotFoundError` do 10.º é um deles). O segundo é o `json.JSONDecodeError`, quando o texto não é JSON válido, e o terceiro é o `ValueError`, quando o JSON é válido mas não é uma lista. Não apanhes todos os erros com `except Exception`. Experimenta-o com os três ficheiros e com o nome de um ficheiro que não existe.
5. Diz por que ordem escreveste os `except`, sabendo que o `JSONDecodeError` é filho do `ValueError`. Esta ideia vem do tema 04 deste ano: [Os except pela ordem errada](../01-python-avancado/04-excecoes-depuracao-e-logging.md#os-except-pela-ordem-errada).
6. Para que serve o `with`?

## Parte E: decompor e organizar

Propõe uma organização em módulos e funções para três tarefas: carregar os Pokémon, selecionar os Pokémon por estado e mostrar os identificadores. Podes partir das funções das partes C e D. Descreve, no `respostas.md`, o que recebe e o que devolve cada função, e pelo que é responsável. Explica onde colocarias o código que arranca o programa e para que serve `if __name__ == "__main__":`. Diz também qual das funções conseguirias testar sem abrir nenhum ficheiro, e porquê.

## Revisão final

As partes em que o resultado não foi o que esperavas, ou em que paraste, mostram-te a matéria do 10.º que vale a pena rever:

- parte A: as listas e os dicionários, as funções e as list comprehensions;
- parte B: as funções, a diferença entre `print` e `return` e onde vive cada variável;
- parte C: as funções e as list comprehensions;
- parte D: os ficheiros, o JSON e as exceções, e o guia do tema 04 deste ano;
- parte E: os módulos e a organização de um projeto.

![Rodapé](../imagens/rodape.png)
