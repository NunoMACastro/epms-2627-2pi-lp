![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Iteração, geração e dinamismo proporcional

Praticas, no cartão de transportes, o `for` sobre um objeto teu, as expressões geradoras, os geradores e um decorador, e distingues um gerador de uma corrotina e de uma metaclasse. Os exercícios 1 a 5 são obrigatórios. Guardas tudo numa pasta nova, `cartao-com-geradores`, fora da pasta do repositório dos alunos, e entregas o `cartao.py` e o `test_cartao.py` como o professor indicar. Para rever: o [guia do tema](06-iteracao-e-geradores.md) e o [laboratório](06-iteracao-e-geradores-laboratorio.md).

## O cenário

Continuas o cartão da [ficha do cartão de transportes](../exercicios/05-testes-com-pytest-exercicios-cartao.md) do tema 05: um `Cartao(numero)` com as viagens que lhe restam, o `carregar(viagens)` e o `validar()`. Tem as três recusas filhas da `ErroDoCartao` e o limite de 50 viagens.

Copia a pasta `cartao-idiomatico`, da [ficha do tema 02](02-python-idiomatico-e-contratos-exercicios.md), com tudo o que tem, para a pasta nova, `cartao-com-geradores`. Se ainda não tens a pasta `cartao-idiomatico`, faz primeiro a ficha do tema 02, que a cria. Antes de mudares alguma coisa, `python3 -m pytest` tem de passar sem falhas.

Nesta ficha, o cartão passa a guardar o histórico, como o extrato de um cartão. Cada carregamento aceite fica no histórico com as viagens carregadas, um número positivo, e cada validação aceite fica como -1. As recusas não entram. Por exemplo, um cartão novo em que se carregam 10 viagens, se valida duas vezes e se carregam mais 5 fica com o histórico `[10, -1, -1, 5]` e com 13 viagens. É o cartão dos exemplos dos exercícios, a que se chama "o cartão do cenário".

## Exercício 1: O cartão percorre-se com for

O cartão guarda o histórico numa lista e percorre-se com `for`: `for movimento in cartao` entrega os movimentos do histórico, pela ordem em que aconteceram. Acrescenta ao `test_cartao.py` um teste para cada caso:

- num cartão novo, `list(cartao)` é `[]`;
- no cartão do cenário, `list(cartao)` é `[10, -1, -1, 5]`;
- num cartão com 45 viagens, carregar 6 é recusado, e `list(cartao)` continua `[45]`;
- num cartão novo, validar é recusado, e `list(cartao)` continua `[]`.

Rever: [Um objeto que se percorre com for](06-iteracao-e-geradores.md#um-objeto-que-se-percorre-com-for).

<details>
<summary>Pista</summary>

Experimenta, num cartão novo, chamar o `validar` dentro de um `try`, e escreve `list(cartao)` a seguir. O que aparece?

</details>

## Exercício 2: Somar sem construir listas

Escreve o método `total_carregado()`, que devolve quantas viagens foram carregadas ao todo. Soma só os movimentos positivos do histórico, sem construir lista nenhuma. Acrescenta dois testes:

- no cartão do cenário, `total_carregado()` dá 15, e `sum(cartao)` dá 13, as viagens que o cartão tem;
- num cartão novo, `total_carregado()` dá 0.

Rever: [Uma expressão geradora](06-iteracao-e-geradores.md#uma-expressão-geradora).

<details>
<summary>Pista</summary>

Experimenta, na consola, `sum(movimento for movimento in [10, -1, -1, 5])`. Dá 13: o que falta mudar para dar 15?

</details>

## Exercício 3: Um gerador dos saldos

O saldo de um cartão é o número de viagens que ele tem. Escreve o método `saldos()`, um gerador que entrega o saldo depois de cada movimento do histórico, pela ordem. Acrescenta três testes:

- no cartão do cenário, `list(cartao.saldos())` é `[10, 9, 8, 13]`;
- num cartão novo, `list(cartao.saldos())` é `[]`;
- no cartão do cenário, dois `next` seguidos ao mesmo gerador dão 10 e 9.

Rever: [Uma função com yield é um gerador](06-iteracao-e-geradores.md#uma-função-com-yield-é-um-gerador).

<details>
<summary>Pista</summary>

Segue de cabeça o histórico `[10, -1, -1, 5]` e diz o saldo depois de cada movimento. O que fazes, de cada vez, para chegar ao saldo seguinte?

</details>

## Exercício 4: Um decorador que regista as validações

Escreve o decorador `registar_validacao` e põe-no por cima do `validar`. Depois de cada validação aceite, o decorador escreve no registo, com `logger.info`, uma linha com o número do cartão e as viagens que ficam, como `Cartão 5678 validado. Viagens: 1.`. Uma validação recusada não escreve nada no registo, e a recusa continua a chegar a quem chamou o `validar`. O programa do fim do `cartao.py` não muda.

Para confirmares, cria na pasta o `validacoes.py`, com este programa. Liga o registo, carrega 2 viagens num cartão e tenta validá-lo três vezes:

```python
"""validacoes.py: um cartão com 2 viagens, validado três vezes, com o registo ligado."""
import logging

from cartao import Cartao, SemViagens

logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(message)s")
cartao = Cartao(5678)
cartao.carregar(2)
for vez in range(3):
    try:
        cartao.validar()
    except SemViagens as erro:
        print(f"Recusado: {erro}")
```

O carregamento das 2 viagens não escreve nada no registo, porque só o `validar` tem o decorador. Com `python3 validacoes.py`, aparece:

```text
[INFO] Cartão 5678 validado. Viagens: 1.
[INFO] Cartão 5678 validado. Viagens: 0.
Recusado: O cartão 5678 não tem viagens.
```

Na última linha aparece a mensagem da tua `SemViagens`, que pode ser outra.

Rever: [Um decorador com uma função de dentro](06-iteracao-e-geradores.md#um-decorador-com-uma-função-de-dentro).

<details>
<summary>Pista</summary>

Experimenta pôr a linha do registo antes da chamada ao método, como no ginásio, e corre o `validacoes.py`. Que números aparecem, e quantas linhas `[INFO]`?

</details>

## Exercício 5: Gerador, corrotina ou metaclasse

Um colega deixou três pedaços de código para o sistema dos cartões. Para cada um, escreve num comentário, no fim do `cartao.py`, se é um gerador, uma corrotina ou uma metaclasse, e o que acontece quando corre a linha indicada. Não precisas de correr o código.

Pedaço A, e a linha `numeros = proximos_numeros(1000)`, seguida de dois `next(numeros)`:

```python
def proximos_numeros(primeiro):
    """Entrega números de cartão seguidos, a começar no primeiro."""
    numero = primeiro
    while True:
        yield numero
        numero = numero + 1


numeros = proximos_numeros(1000)
```

Pedaço B, e a última linha, `validar_na_porta(cartao, 2)`, num cartão com 3 viagens:

```python
import asyncio


async def validar_na_porta(cartao, segundos):
    """Espera que o passageiro chegue à porta e valida o cartão."""
    await asyncio.sleep(segundos)
    cartao.validar()


validar_na_porta(cartao, 2)
```

Pedaço C, e a linha `class CartaoJovem(TipoDeCartao):`:

```python
class RegistoDeCartoes(type):
    """Guarda o nome de cada tipo de cartão criado com ela."""

    tipos = []

    def __new__(metaclasse, nome, bases, atributos):
        """Cria a classe, como o type faria, e guarda o nome dela."""
        classe = super().__new__(metaclasse, nome, bases, atributos)
        RegistoDeCartoes.tipos.append(nome)
        return classe


class TipoDeCartao(metaclass=RegistoDeCartoes):
    """Um tipo de cartão de transportes."""


class CartaoJovem(TipoDeCartao):
    """O cartão com desconto para estudantes."""
```

Rever: [Iterador, gerador, corrotina e metaclasse lado a lado](06-iteracao-e-geradores.md#iterador-gerador-corrotina-e-metaclasse-lado-a-lado).

<details>
<summary>Pista</summary>

Se tiveres dúvidas, corre cada pedaço num ficheiro à parte, com um `print` no fim. No A, `print(next(numeros))`, duas vezes. No B, `print(cartao.viagens)`, com um `Cartao` de 3 viagens criado antes da última linha. No C, `print(RegistoDeCartoes.tipos)`.

</details>

## Desafios

### Desafio 1: Os saldos com o itertools

Reescreve o corpo do `saldos()` numa só linha, com o `itertools.accumulate`. Os três testes do exercício 3 continuam a passar. Num comentário, por cima da linha, diz se o `saldos()` continua a ser um gerador, e porque é que os testes não dão pela diferença.

### Desafio 2: Gastar o cartão viagem a viagem

Escreve o método `gastar()`, um gerador que valida uma viagem por cada pedido e entrega as viagens que ficam, até o cartão ficar sem viagens. Nunca lança a `SemViagens`. Escreve os testes:

- num cartão com 3 viagens, criar o `gastar()` não valida nada, e o primeiro `next` dá 2;
- num cartão com 3 viagens, `list(cartao.gastar())` é `[2, 1, 0]`, e o histórico fica `[3, -1, -1, -1]`;
- num cartão novo, `list(cartao.gastar())` é `[]`, sem nenhuma recusa.

### Desafio 3: O registo das recusas

O decorador passa a escrever também as validações recusadas, com o nível de aviso: `[WARNING] Cartão 5678: validação recusada, sem viagens.`. A recusa continua a chegar a quem chamou, e o `validacoes.py` mostra esta linha logo antes do `Recusado:`. Dentro de um `except`, um `raise` sozinho, sem nada a seguir, lança outra vez a exceção que foi apanhada.

### Desafio 4: Uma metaclasse no cartão?

Uma metaclasse como a do pedaço C faz falta no teu cartão? Responde, com a razão, num comentário no fim do `cartao.py`, a seguir ao do exercício 5.

## Critérios de conclusão

- Na pasta, `python3 -m pytest` passa sem falhas, com os testes antigos e os dos exercícios 1 a 3.
- O cartão percorre-se com `for`, e as recusas não entram no histórico.
- O `total_carregado()` soma sem construir listas, e o `saldos()` é um gerador.
- `python3 validacoes.py` mostra as três linhas do exercício 4, e `python3 cartao.py` continua a mostrar as seis linhas de antes.
- O comentário do exercício 5 está no fim do `cartao.py`, com os três pedaços.

![Rodapé](../../imagens/rodape.png)
