![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Iteração, geração e dinamismo proporcional

Praticas, no cartão de transportes, os geradores, o `for` sobre um objeto teu, as expressões geradoras, um decorador e um gestor de contexto. No fim, distingues um gerador de uma corrotina e de uma metaclasse. Os exercícios 1 a 9 são obrigatórios. Os programas ficam numa pasta nova, `cartao-com-geradores`, fora da pasta do repositório dos alunos, e as respostas por palavras num só ficheiro, o `respostas.md`. Para rever: o [guia do tema](06-iteracao-e-geradores.md) e o [laboratório](06-iteracao-e-geradores-laboratorio.md).

## O cenário

Continuas o cartão da [ficha do cartão de transportes](../exercicios/05-testes-com-pytest-exercicios-cartao.md) do tema 05: um `Cartao(numero)` com as viagens que lhe restam, o `carregar(viagens)` e o `validar()`. Tem as três recusas filhas da `ErroDoCartao` e o limite de 50 viagens.

Copia para a pasta nova o teu `cartao.py` e o teu `test_cartao.py`, como ficaram no fim dessa ficha. Se o teu cartão usa outros nomes nos atributos, usa os teus no lugar de `numero` e `viagens`. Abre só essa pasta no VS Code, e corre lá os comandos. Antes de mudares alguma coisa, `python3 -m pytest` tem de passar sem falhas. Os casos de cada exercício são testes: os do cartão escrevem-se no `test_cartao.py`.

## Geradores

### Exercício 1: Prever um gerador

Na pasta, cria o ficheiro `previsoes.py` com este programa:

```python
# previsoes.py: o que mostra um gerador, e quando.
def numeros_impressos(primeiro, quantos):
    """Gerador: entrega números de cartão seguidos, a começar no primeiro."""
    print("A impressora liga-se.")
    for numero in range(primeiro, primeiro + quantos):
        yield numero
    print("A impressora desliga-se.")


numeros = numeros_impressos(1000, 3)
print("Gerador criado.")
print(next(numeros))
print(next(numeros))
print(list(numeros))
print(list(numeros))
```

Descobre, sem executar, o que o programa mostra, linha a linha, e confirma executando. No `respostas.md`, explica porque é que a última linha é a que é.

Rever: [Uma função com yield é um gerador](06-iteracao-e-geradores.md#uma-função-com-yield-é-um-gerador).

<details>
<summary>Pista</summary>

Segue o gerador com uma tabela, como a do guia: o que se pede, o que corre no corpo e o que é entregue. O `list` pede valores até receber o quê?

</details>

### Exercício 2: Números de cartão sem fim

A máquina que imprime os cartões precisa de números seguidos, e ninguém sabe quantos vão ser. Os geradores ficam num ficheiro novo, o `numeros.py`, e os testes no `test_numeros.py`.

**a)** Escreve o gerador `numeros_de_cartao(primeiro)`, que entrega os números a partir do `primeiro`, sem fim.

**b)** Alguns números já estão usados. Escreve o gerador `numeros_livres(primeiro, usados)`, que recebe também a lista dos usados e os salta.

Os casos, em que o `islice` corta os três primeiros:

- a partir do 1000, os três primeiros são `[1000, 1001, 1002]`;
- a partir do 1000, com o 1001 e o 1002 usados, os três primeiros livres são `[1000, 1003, 1004]`;
- a partir do 1000, com o 1000 usado, são `[1001, 1002, 1003]`;
- a partir do 1000, com a lista dos usados vazia, são `[1000, 1001, 1002]`.

Rever: [Uma função com yield é um gerador](06-iteracao-e-geradores.md#uma-função-com-yield-é-um-gerador) e [O itertools: contar sem fim e cortar](06-iteracao-e-geradores.md#o-itertools-contar-sem-fim-e-cortar).

<details>
<summary>Pista</summary>

Num teste, nunca peças o `list` de um gerador sem fim. Corta-o primeiro.

</details>

### Exercício 3: Os números que mudam

Uma máquina de ensaio tem de imprimir sempre os mesmos cartões, a começar no 1000. Um colega acrescentou isto ao teu `numeros.py`:

```python
from itertools import islice

numeros = numeros_de_cartao(1000)


def primeiros_numeros(quantos):
    """Devolve uma lista com os primeiros números, sempre a começar no 1000."""
    return list(islice(numeros, quantos))
```

A primeira chamada, `primeiros_numeros(3)`, devolve `[1000, 1001, 1002]`. A segunda, igual, devolve outra lista, sem erro nenhum. Copia o código para o fim do `numeros.py` e escreve um teste com três chamadas seguidas. As duas primeiras, a `primeiros_numeros(3)`, dão a mesma lista. A última, a `primeiros_numeros(5)`, dá `[1000, 1001, 1002, 1003, 1004]`. Vê o teste falhar, e só depois corrige a causa.

No fim do `numeros.py`, escreve o relatório do erro em três linhas de comentário: `# Caso:`, com o que devia dar e o que deu, `# Causa:` e `# Mudei:`.

Rever: [Uma função com yield é um gerador](06-iteracao-e-geradores.md#uma-função-com-yield-é-um-gerador).

<details>
<summary>Pista</summary>

Quantos geradores cria este programa, com três chamadas à função? E de que número parte a segunda?

</details>

## O cartão com histórico

Daqui em diante, o cartão guarda o histórico, como o extrato de um cartão. Cada carregamento aceite fica no histórico com as viagens carregadas, um número positivo, e cada validação aceite fica como -1. As recusas não entram. Um cartão novo em que se carregam 10 viagens, se valida duas vezes e se carregam mais 5 fica com o histórico `[10, -1, -1, 5]` e com 13 viagens. É o cartão dos casos de teste, a que se chama "o cartão do cenário".

### Exercício 4: O cartão percorre-se com for

**a)** O cartão passa a ter o atributo `historico`, uma lista. Os casos:

- num cartão novo, o histórico é `[]`;
- no cartão do cenário, é `[10, -1, -1, 5]`;
- num cartão com 45 viagens, carregar 6 é recusado, e o histórico continua `[45]`;
- num cartão novo, validar é recusado, e o histórico continua `[]`.

**b)** O cartão percorre-se com `for`: `for movimento in cartao` entrega os movimentos do histórico, pela ordem. O caso:

- no cartão do cenário, `list(cartao)` é `[10, -1, -1, 5]`.

Rever: [Um objeto que se percorre com for](06-iteracao-e-geradores.md#um-objeto-que-se-percorre-com-for).

<details>
<summary>Pista</summary>

Na alínea a), experimenta chamar o `validar` num cartão novo, dentro de um `try`, e escreve o histórico a seguir. O que aparece?

</details>

### Exercício 5: Somar sem construir listas

Escreve o método `total_carregado()`, que devolve quantas viagens foram carregadas ao todo. Soma só os movimentos positivos do histórico, sem construir lista nenhuma. Os casos:

- no cartão do cenário, `total_carregado()` dá 15, e `sum(cartao)` dá 13, as viagens que o cartão tem;
- num cartão novo, `total_carregado()` dá 0.

Rever: [Uma expressão geradora](06-iteracao-e-geradores.md#uma-expressão-geradora).

<details>
<summary>Pista</summary>

Experimenta, na consola, `sum(movimento for movimento in [10, -1, -1, 5])`. Dá 13: o que falta mudar para dar 15?

</details>

### Exercício 6: Um gerador dos saldos

O saldo de um cartão é o número de viagens que ele tem. Escreve o método `saldos()`, um gerador que entrega o saldo depois de cada movimento do histórico, pela ordem. Os casos:

- no cartão do cenário, `list(cartao.saldos())` é `[10, 9, 8, 13]`;
- num cartão novo, `list(cartao.saldos())` é `[]`;
- no cartão do cenário, dois `next` seguidos ao mesmo gerador dão 10 e 9, e o cartão continua com 13 viagens.

Rever: [Uma função com yield é um gerador](06-iteracao-e-geradores.md#uma-função-com-yield-é-um-gerador).

<details>
<summary>Pista</summary>

Segue de cabeça o histórico `[10, -1, -1, 5]` e diz o saldo depois de cada movimento. O que fazes, de cada vez, para chegar ao saldo seguinte?

</details>

## À volta do cartão

### Exercício 7: Um decorador que regista as validações

**a)** Num ficheiro novo, o `avisos.py`, escreve o decorador `avisar`. Cada vez que alguém chama a função decorada, aparece primeiro `Atenção.`, e só depois ela corre. Experimenta-o com esta função, no mesmo ficheiro:

```python
@avisar
def fechar_portas():
    """Fecha as portas do autocarro."""
    print("As portas fecham.")


fechar_portas()
fechar_portas()
```

O programa mostra:

```text
Atenção.
As portas fecham.
Atenção.
As portas fecham.
```

**b)** No `cartao.py`, antes da classe `Cartao`, cria o `logger` e escreve o decorador `registar_validacao`. Põe-no por cima do `validar`. Depois de cada validação aceite, o decorador escreve no registo, com `logger.info`, uma linha com o número do cartão e as viagens que ficam, como `Cartão 5678 validado. Viagens: 1.`. Uma validação recusada não escreve nada no registo, e a recusa continua a chegar a quem chamou o `validar`. O programa do fim do `cartao.py` não muda.

Para confirmares, cria na pasta o `validacoes.py`, com este programa, que liga o registo, carrega 2 viagens num cartão e tenta validá-lo três vezes:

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

Na alínea b), experimenta pôr a linha do registo antes da chamada ao método, como no ginásio, e corre o `validacoes.py`. Que números aparecem, e quantas linhas `[INFO]`?

</details>

### Exercício 8: Experimentar sem gastar

Queres experimentar o que acontece a um cartão, e deixá-lo como estava. No `cartao.py`, a seguir à classe, escreve o gestor de contexto `simulacao(cartao)`. Dentro do bloco do `with`, o cartão usa-se à vontade. À saída, volta a ter as viagens e o histórico de antes. É assim também quando o bloco acaba com uma recusa. Os casos:

- num cartão com 3 viagens, dentro do bloco validam-se duas, e fica 1. Depois do bloco, o cartão tem outra vez 3, e o histórico é `[3]`;
- num cartão com 1 viagem, valida-se duas vezes dentro do bloco. A `SemViagens` sai do `with` e chega ao código que o tem, e o cartão fica outra vez com 1 viagem e o histórico `[1]`;
- num cartão com 45 viagens, dentro do bloco valida-se uma e tenta-se carregar 20. A `LimiteUltrapassado` sai do `with`, e o cartão fica outra vez com 45 viagens e o histórico `[45]`.

Nos testes com recusa, o `with simulacao(cartao)` fica dentro do `with pytest.raises(...)`. Ao contrário, a recusa nunca chegava à `simulacao`, e o teste passava sem a experimentar.

Rever: [Um gestor de contexto arruma no fim](06-iteracao-e-geradores.md#um-gestor-de-contexto-arruma-no-fim).

<details>
<summary>Pista</summary>

Guardar o histórico à entrada com `antes = cartao.historico` guarda uma cópia da lista, ou a mesma lista? O `list(...)` constrói sempre uma lista nova.

</details>

### Exercício 9: Gerador, corrotina ou metaclasse

Um colega deixou três pedaços de código para o sistema dos cartões. Para cada um, diz no `respostas.md` se é um gerador, uma corrotina ou uma metaclasse, por onde o reconheces e o que acontece quando corre a linha indicada. Não precisas de correr o código.

Pedaço A, e a linha `portas = portas_da_estacao()`, seguida de dois `next(portas)`:

```python
def portas_da_estacao():
    """Entrega a porta por onde sai cada passageiro, uma de cada vez."""
    while True:
        yield "Porta Norte"
        yield "Porta Sul"


portas = portas_da_estacao()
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

Se tiveres dúvidas, corre cada pedaço num ficheiro à parte, com um `print` no fim. No A, `print(next(portas))`, duas vezes. No B, `print(cartao.viagens)`, com um `Cartao` de 3 viagens criado antes da última linha. No C, `print(RegistoDeCartoes.tipos)`.

</details>

## Desafios

### Desafio 1: Os saldos com o itertools

O `accumulate`, do módulo `itertools`, entrega as somas acumuladas. Reescreve o corpo do `saldos()` numa só linha, com ele. Os três testes do exercício 6 continuam a passar. No `respostas.md`, diz se o `saldos()` continua a ser um gerador, e porque é que os testes não dão pela diferença.

Rever: [O itertools: contar sem fim e cortar](06-iteracao-e-geradores.md#o-itertools-contar-sem-fim-e-cortar).

<details>
<summary>Pista</summary>

O `accumulate` está no bloco "Para ires mais longe" dessa secção. Para veres o que o `saldos()` passa a devolver, usa o `type`.

</details>

### Desafio 2: Gastar o cartão viagem a viagem

Escreve o método `gastar()`, um gerador que valida uma viagem por cada pedido e entrega as viagens que ficam, até o cartão ficar sem viagens. Nunca lança a `SemViagens`. Escreve os testes:

- num cartão com 3 viagens, criar o `gastar()` não valida nada, e o primeiro `next` dá 2;
- num cartão com 3 viagens, `list(cartao.gastar())` é `[2, 1, 0]`, e o histórico fica `[3, -1, -1, -1]`;
- num cartão novo, `list(cartao.gastar())` é `[]`, sem nenhuma recusa.

Rever: [Um gerador só trabalha quando lhe pedem](06-iteracao-e-geradores.md#um-gerador-só-trabalha-quando-lhe-pedem).

<details>
<summary>Pista</summary>

É um gerador que muda o cartão em cada pedido, como o `turnos` do ginásio. A verificação de que ainda há viagens fica antes ou depois da validação?

</details>

### Desafio 3: O registo das recusas

O decorador passa a escrever também as validações recusadas, com o nível de aviso: `[WARNING] Cartão 5678: validação recusada, sem viagens.`. A recusa continua a chegar a quem chamou, e o `validacoes.py` mostra esta linha logo antes do `Recusado:`. Dentro de um `except`, um `raise` sozinho, sem nada a seguir, lança outra vez a exceção que foi apanhada.

Rever: [Um decorador com uma função de dentro](06-iteracao-e-geradores.md#um-decorador-com-uma-função-de-dentro).

<details>
<summary>Pista</summary>

A recusa é uma exceção que sai da chamada ao método original. Em que sítio da função de dentro a podes ver passar?

</details>

## Critérios de conclusão

- Na pasta, `python3 -m pytest` passa sem falhas, com os testes antigos e os que cada exercício pede.
- O `numeros_de_cartao`, o `numeros_livres` e o `saldos()` do exercício 6 são geradores, com `yield`.
- O cartão percorre-se com `for`, e as recusas não entram no histórico.
- O `numeros.py` acaba com o relatório do exercício 3, em três linhas.
- `python3 avisos.py` e `python3 validacoes.py` mostram as linhas do exercício 7, e `python3 cartao.py` continua a mostrar as seis linhas de antes.
- O `respostas.md` tem as respostas dos exercícios 1 e 9.

![Rodapé](../../imagens/rodape.png)
