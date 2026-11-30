![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Python idiomático e contratos simples

Praticas, no cartão de transportes que escreveste no tema 05, as formas idiomáticas e as anotações de tipo, com os teus testes a confirmar que o cartão faz o mesmo. Os exercícios 1 a 4 são obrigatórios. Guardas tudo numa pasta nova, `cartao-idiomatico`, fora da pasta do repositório dos alunos, e entregas os ficheiros dela como o professor indicar. Para rever: o [guia do tema](02-python-idiomatico-e-contratos.md) e o [laboratório](02-python-idiomatico-e-contratos-laboratorio.md).

## O cenário

O cartão é o da [ficha do cartão de transportes](../exercicios/05-testes-com-pytest-exercicios-cartao.md) do tema 05. A classe `Cartao` cria-se com o número, como `Cartao(1234)`, e tem o `carregar(viagens)` e o `validar()`. Guarda o número no atributo `numero` e as viagens que ainda tem no atributo `viagens`. As recusas são a `CarregamentoInvalido`, a `SemViagens` e a `LimiteUltrapassado`, filhas da `ErroDoCartao`, e um cartão nunca passa de 50 viagens.

Copia o teu `cartao.py` e o teu `test_cartao.py` para a pasta `cartao-idiomatico`. Antes de mudares alguma coisa, `python3 -m pytest` tem de passar sem falhas, e `python3 cartao.py` tem de mostrar as seis linhas do exercício 5 dessa ficha. Se ainda não tens o cartão, faz primeiro os exercícios 1 a 5 da ficha do tema 05. Se o teu usa outros nomes nos atributos, usa os teus no lugar de `numero` e `viagens`.

## Exercício 1: Prever antes de correr

Na pasta, cria o ficheiro `previsoes.py` com este programa:

```python
# previsoes.py: o que mostra cada print, e porquê.
viagens = [3, 0, 12]
print(bool(viagens[0]), bool(viagens[1]), bool(-2))
print(bool(""), bool("0"), bool([]))
print(0 < viagens[1] <= 50, 0 < viagens[2] <= 50)
print("com viagens" if viagens[1] else "sem viagens")
print(12 in viagens, "12" in viagens)
```

Sem correres o programa, escreve um comentário à frente de cada `print`. O comentário diz o que o `print` mostra e porquê. A razão serve para todos os valores da linha.

Rever: [O valor de verdade: o que conta como falso](02-python-idiomatico-e-contratos.md#o-valor-de-verdade-o-que-conta-como-falso), [Comparações encadeadas](02-python-idiomatico-e-contratos.md#comparações-encadeadas) e [O operador in procura numa coleção](02-python-idiomatico-e-contratos.md#o-operador-in-procura-numa-coleção).

<details>
<summary>Pista</summary>

Num texto, conta o tamanho, e não o que está escrito. O `in` compara com o `==`. Um número e um texto nunca são iguais.

</details>

## Exercício 2: O contrato do cartão

a) No `cartao.py`, anota o tipo de cada parâmetro e do valor devolvido em todos os métodos do `Cartao`, incluindo o construtor. Os teus testes continuam a passar.

b) A anotação do `carregar` diz que as viagens são um número inteiro. Acrescenta ao `test_cartao.py` um teste para este caso: num cartão com 4 viagens, `carregar("10")` dá erro, e o cartão continua com 4. O teste confirma o erro com o `pytest.raises` e com a classe de exceção que o Python lança de facto.

Rever: [As anotações de tipo dizem o que entra e o que sai](02-python-idiomatico-e-contratos.md#as-anotações-de-tipo-dizem-o-que-entra-e-o-que-sai) e [Uma anotação não é uma validação](02-python-idiomatico-e-contratos.md#uma-anotação-não-é-uma-validação).

<details>
<summary>Pista</summary>

Para descobrires que exceção aparece, chama `carregar("10")` num cartão, fora do `pytest.raises`, e lê a última linha do traceback. É uma das tuas exceções, ou uma do Python?

</details>

## Exercício 3: Mais curto, mas igual?

Um colega propõe trocar, no teu `carregar`, a condição que recusa os carregamentos de zero viagens ou menos por `if not viagens:`, "porque é mais idiomático". Experimenta a mudança, com os teus testes, e decide se a aceitas. No `cartao.py`, deixa a versão que escolheres e, por cima dessa linha, um comentário com a decisão e a razão.

Rever: [Mais curto não quer dizer igual](02-python-idiomatico-e-contratos.md#mais-curto-não-quer-dizer-igual).

<details>
<summary>Pista</summary>

Pensa nos carregamentos que a ficha do tema 05 mandava recusar. Para cada um, o que dá o `not viagens`?

</details>

## Exercício 4: A média da bilheteira

A bilheteira quer saber a média das viagens de uma lista de cartões. Um colega escreveu esta função, num ficheiro novo, `bilheteira.py`:

```python
"""bilheteira.py: contas que a bilheteira faz com uma lista de cartões."""


def media_de_viagens(cartoes):
    """Devolve a média das viagens dos cartões da lista."""
    total = 0
    for cartao in cartoes:
        total = total + cartao.viagens
    return total / len(cartoes)
```

Reescreve a função de forma idiomática, com anotações. Com a lista vazia, a função devolve `None`, em vez de rebentar, e a docstring diz isso. Escreve os testes num ficheiro novo, `test_bilheteira.py`:

- os cartões 1111, com 2 viagens, 2222, com 10, e 3333, sem viagens, dão a média 4.0;
- só o cartão 4444, com 7 viagens, dá 7.0;
- a lista vazia dá `None`.

Rever: [Uma list comprehension constrói uma lista](02-python-idiomatico-e-contratos.md#uma-list-comprehension-constrói-uma-lista), [Os casos vazios precisam de guarda](02-python-idiomatico-e-contratos.md#os-casos-vazios-precisam-de-guarda) e [Anotações com listas e com None](02-python-idiomatico-e-contratos.md#anotações-com-listas-e-com-none).

<details>
<summary>Pista</summary>

Corre a versão do colega com a lista vazia, para veres onde rebenta. E pensa na anotação do retorno: a função devolve sempre um número?

</details>

## Desafios

### Desafio 1: Pode carregar?

Acrescenta ao `Cartao` o método `pode_carregar(viagens)`, que devolve `True` se um carregamento dessas viagens seria aceite, e `False` se seria recusado, sem mudar o cartão. Leva anotações e docstring. Por baixo da docstring, uma só linha, com uma comparação encadeada.

Escreve no `test_cartao.py` os testes destes casos:

- num cartão com 45 viagens, `pode_carregar(5)` dá `True`;
- num cartão com 45 viagens, `pode_carregar(6)` dá `False`, e o cartão continua com 45;
- num cartão com 45 viagens, `pode_carregar(0)` dá `False`;
- num cartão novo, `pode_carregar(50)` dá `True`.

Rever: [Comparações encadeadas](02-python-idiomatico-e-contratos.md#comparações-encadeadas).

<details>
<summary>Pista</summary>

Escreve primeiro o intervalo dos pedidos aceites, em palavras. Qual é o menor? E o maior? O maior depende das viagens que o cartão já tem.

</details>

### Desafio 2: Os cartões a acabar

Outro colega escreveu, para o `bilheteira.py`, esta função, que não segue o PEP 8:

```python
def CartoesAAcabar(Cartoes):
  """Devolve os números dos cartões com menos de 3 viagens."""
  Numeros=[]
  for c in Cartoes:
    if c.viagens<3:
      Numeros.append(c.numero)
  return Numeros
```

Reescreve-a de forma idiomática, com anotações e com os nomes e os espaços do PEP 8. Escreve os testes: os cartões 1111, com 2 viagens, 2222, com 10, e 3333, sem viagens, dão `[1111, 3333]`; a lista vazia dá `[]`. Se mudares o nome da função, os testes usam o nome novo.

### Desafio 3: O resumo do cartão

Acrescenta ao `Cartao` o método `resumo()`, com anotações, que devolve um texto: `"Cartão 1234, viagens: 15"` num cartão com 15 viagens, e `"Cartão 1234, sem viagens"` num cartão sem viagens. Por baixo da docstring, uma só linha, com um operador condicional. Escreve os testes dos dois casos, e de um cartão com 1 viagem, que dá `"Cartão 1234, viagens: 1"`.

### Desafio 4: Por ordem de viagens

Acrescenta ao `bilheteira.py` uma função que recebe uma lista de cartões e devolve uma lista nova com os números deles, do cartão com menos viagens para o que tem mais. A lista original não muda. Com os cartões 1111, com 2 viagens, 2222, com 10, e 3333, sem viagens, o resultado é `[3333, 1111, 2222]`. Escreve os testes, também o da lista vazia.

### Desafio 5: As validações de cada cartão

Um colega quis que cada cartão contasse as validações. No `cartao.py`, antes da classe `Cartao`, escreveu:

```python
validacoes = 0


def contar_validacao():
    """Conta mais uma validação."""
    validacoes = validacoes + 1
```

E, no fim do `validar`, acrescentou a linha `contar_validacao()`. Experimenta a mudança, com os teus testes. Escreve num comentário, no `cartao.py`, porque é que a versão do colega dá erro. Depois, muda o cartão para cada um contar as suas validações num atributo, `validacoes`, sem variáveis globais. Casos de teste:

- um cartão novo tem 0 validações;
- um cartão com 3 viagens, validado duas vezes, tem 2 validações;
- uma validação recusada, num cartão sem viagens, não conta;
- validar o cartão 1111 não muda as validações do cartão 2222.

### Desafio 6: A média num texto

Acrescenta ao `bilheteira.py` uma função que usa a `media_de_viagens` do exercício 4 e devolve a média num texto, com uma casa decimal. Escreve os testes destes casos:

- os cartões 1111, com 2 viagens, 2222, com 10, e 3333, sem viagens, dão `"Média: 4.0 viagens"`;
- três cartões, com 1, 1 e 2 viagens, dão `"Média: 1.3 viagens"`;
- dois cartões sem viagens dão `"Média: 0.0 viagens"`;
- a lista vazia dá `"Sem cartões, não há média."`.

## Critérios de conclusão

- O `previsoes.py` tem, à frente de cada `print`, o que ele mostra e a razão.
- Todos os métodos do `Cartao` têm anotações, e o `test_cartao.py` tem o teste do `carregar("10")`.
- O `cartao.py` tem a decisão sobre o `if not viagens:` num comentário, com a razão.
- A `media_de_viagens` devolve `None` com a lista vazia, e o `test_bilheteira.py` tem os três testes.
- Na pasta, `python3 -m pytest` passa sem falhas, e `python3 cartao.py` mostra as mesmas seis linhas de antes.

![Rodapé](../../imagens/rodape.png)
