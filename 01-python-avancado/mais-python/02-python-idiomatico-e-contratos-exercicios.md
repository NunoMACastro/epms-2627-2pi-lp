![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Python idiomático e contratos simples

Praticas, no cartão de transportes que escreveste no tema 05, as formas idiomáticas e as anotações de tipo, com os teus testes a confirmar que o cartão faz o mesmo. Os exercícios 1 a 8 são obrigatórios. Usam todas as partes do guia: lê-o até ao fim antes de começares. Os programas ficam numa pasta nova, `cartao-idiomatico`, fora da pasta do repositório dos alunos, e as respostas por palavras num só ficheiro, o `respostas.md`. Para rever: o [guia do tema](02-python-idiomatico-e-contratos.md) e o [laboratório](02-python-idiomatico-e-contratos-laboratorio.md).

## O cenário

O cartão é o da [ficha do cartão de transportes](../exercicios/05-testes-com-pytest-exercicios-cartao.md) do tema 05. A classe `Cartao` cria-se com o número, como `Cartao(1234)`, e tem o `carregar(viagens)` e o `validar()`. Guarda o número no atributo `numero` e as viagens que ainda tem no atributo `viagens`. As recusas são a `CarregamentoInvalido`, a `SemViagens` e a `LimiteUltrapassado`, filhas da `ErroDoCartao`, e um cartão nunca passa de 50 viagens.

A bilheteira trabalha com listas de cartões. Nos casos de teste, "os três cartões" são o 1111, com 2 viagens, o 2222, com 10, e o 3333, acabado de criar, sem viagens.

Copia o teu `cartao.py` e o teu `test_cartao.py` para a pasta `cartao-idiomatico`. Abre só essa pasta no VS Code, e corre lá os comandos. Antes de mudares alguma coisa, `python3 -m pytest` tem de passar sem falhas, e `python3 cartao.py` tem de mostrar as seis linhas do exercício 5 dessa ficha. Se ainda não tens o cartão, faz primeiro os exercícios 1 a 5 da ficha do tema 05. Se o teu usa outros nomes nos atributos, usa os teus no lugar de `numero` e `viagens`.

## Uma linha de cada vez

### Exercício 1: Prever antes de correr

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

Descobre, sem executar, o que mostra cada `print`, e confirma executando. No `respostas.md`, explica porque é que o `bool("0")` e o `"12" in viagens` dão o que dão.

Rever: [O valor de verdade: o que conta como falso](02-python-idiomatico-e-contratos.md#o-valor-de-verdade-o-que-conta-como-falso), [Comparações encadeadas](02-python-idiomatico-e-contratos.md#comparações-encadeadas) e [O operador in procura numa coleção](02-python-idiomatico-e-contratos.md#o-operador-in-procura-numa-coleção).

<details>
<summary>Pista</summary>

Relê, no guia, a lista dos valores que contam como falsos. E pergunta com que é que o `in` compara cada elemento da lista.

</details>

### Exercício 2: Uma lista numa linha

As contas da bilheteira ficam num ficheiro novo, o `bilheteira.py`, e os testes delas no `test_bilheteira.py`.

**a)** Escreve a função `numeros(cartoes)`, que devolve uma lista com o número de cada cartão. Por baixo da docstring, uma só linha.

**b)** Um colega escreveu esta função, que não segue o PEP 8:

```python
def CartoesAAcabar(Cartoes):
  """Devolve os números dos cartões com menos de 3 viagens."""
  Numeros=[]
  for c in Cartoes:
    if c.viagens<3:
      Numeros.append(c.numero)
  return Numeros
```

Reescreve-a de forma idiomática, com os nomes e os espaços do PEP 8.

**c)** Escreve a função `ha_cartao(numero, cartoes)`, que diz se algum dos cartões da lista tem esse número. Por baixo da docstring, uma só linha, com o operador `in`.

Escreve os testes destes casos:

- os números dos três cartões são `[1111, 2222, 3333]`;
- com os três cartões, os que estão a acabar são `[1111, 3333]`;
- um cartão com 3 viagens não está a acabar;
- com a lista vazia, as duas primeiras funções dão `[]`;
- com os três cartões, `ha_cartao(2222, cartoes)` dá `True`, e `ha_cartao(4444, cartoes)` dá `False`.

Rever: [Uma list comprehension constrói uma lista](02-python-idiomatico-e-contratos.md#uma-list-comprehension-constrói-uma-lista), [O PEP 8, o estilo comum do Python](02-python-idiomatico-e-contratos.md#o-pep-8-o-estilo-comum-do-python) e [O operador in procura numa coleção](02-python-idiomatico-e-contratos.md#o-operador-in-procura-numa-coleção).

<details>
<summary>Pista</summary>

Na alínea b), a list comprehension filtra e transforma ao mesmo tempo. O que entra na lista nova: o cartão, ou o número dele? Na c), o `in` compara o número com cada elemento de uma lista. Que lista tens só com números?

</details>

### Exercício 3: Três perguntas ao cartão

Os três métodos ficam no `Cartao`, cada um com uma docstring e, por baixo dela, uma só linha.

**a)** O `pode_carregar(viagens)` devolve `True` se um carregamento dessas viagens seria aceite, e `False` se seria recusado, sem mudar o cartão. Usa uma comparação encadeada. Os casos, a testar no `test_cartao.py`:

- num cartão com 45 viagens, `pode_carregar(5)` dá `True`;
- num cartão com 45 viagens, `pode_carregar(6)` dá `False`, e o cartão continua com 45;
- num cartão com 45 viagens, `pode_carregar(0)` e `pode_carregar(-5)` dão `False`;
- num cartão novo, `pode_carregar(50)` dá `True`.

**b)** O `resumo()` devolve um texto. Usa um operador condicional. Esta linha pode passar dos 79 caracteres. Os casos:

- com 15 viagens, dá `"Cartão 1234, viagens: 15"`;
- com 1 viagem, dá `"Cartão 1234, viagens: 1"`;
- sem viagens, dá `"Cartão 1234, sem viagens"`.

**c)** A bilheteira bloqueia os cartões perdidos, e guarda os números deles numa lista. O `pode_viajar(bloqueados)` recebe essa lista e devolve `True` se o cartão tem viagens e não está bloqueado. Os casos, com o cartão 1234:

- com 5 viagens e a lista `[1111, 2222]`, dá `True`;
- com 5 viagens e a lista `[1111, 1234]`, dá `False`;
- com 5 viagens e a lista vazia, dá `True`;
- sem viagens e com a lista `[1111, 2222]`, dá `False`.

Rever: [Comparações encadeadas](02-python-idiomatico-e-contratos.md#comparações-encadeadas), [O operador condicional escolhe um de dois valores](02-python-idiomatico-e-contratos.md#o-operador-condicional-escolhe-um-de-dois-valores) e [O operador in procura numa coleção](02-python-idiomatico-e-contratos.md#o-operador-in-procura-numa-coleção).

<details>
<summary>Pista</summary>

Na alínea a), escreve primeiro o intervalo dos pedidos aceites, em palavras. Qual é o menor? E o maior? O maior depende das viagens que o cartão já tem.

</details>

## Contratos e comportamento

### Exercício 4: O contrato do cartão

**a)** No `cartao.py`, anota o tipo de cada parâmetro e do valor devolvido em todos os métodos do `Cartao`, incluindo o construtor e os três do exercício 3. No `bilheteira.py`, anota as três funções do exercício 2. Os teus testes continuam a passar.

**b)** A anotação do `carregar` diz que as viagens são um número inteiro, mas o Python não a verifica. Mesmo assim, num cartão com 4 viagens, `carregar("10")` dá um erro, que vem de uma linha do método, e o cartão continua com 4. Acrescenta ao `test_cartao.py` um teste para este caso, com o `pytest.raises` e a classe de exceção que o Python lança de facto.

Rever: [As anotações de tipo dizem o que entra e o que sai](02-python-idiomatico-e-contratos.md#as-anotações-de-tipo-dizem-o-que-entra-e-o-que-sai) e [Uma anotação não é uma validação](02-python-idiomatico-e-contratos.md#uma-anotação-não-é-uma-validação). Para as listas: [Anotações com listas e com None](02-python-idiomatico-e-contratos.md#anotações-com-listas-e-com-none).

<details>
<summary>Pista</summary>

Para descobrires que exceção aparece, chama `carregar("10")` num cartão, fora do `pytest.raises`, e lê a última linha do traceback. É uma das tuas exceções, ou uma do Python? E na alínea a), vê que nomes usam as anotações do `bilheteira.py`, e se ele os importa.

</details>

### Exercício 5: Mais curto, mas igual?

Um colega propõe trocar, no teu `carregar`, a condição que recusa os carregamentos de zero viagens ou menos por `if not viagens:`, "porque é mais idiomático". Experimenta a mudança, com os teus testes, e decide se a aceitas. Deixa no `cartao.py` a versão que escolheres. No `respostas.md`, escreve a decisão e a razão.

Rever: [Mais curto não quer dizer igual](02-python-idiomatico-e-contratos.md#mais-curto-não-quer-dizer-igual).

<details>
<summary>Pista</summary>

Pensa nos carregamentos que a ficha do tema 05 mandava recusar. Para cada um, o que dá o `not viagens`?

</details>

## Contas da bilheteira

### Exercício 6: A média da bilheteira

A bilheteira quer saber a média das viagens de uma lista de cartões. Um colega escreveu esta função:

```python
def media_de_viagens(cartoes):
    """Devolve a média das viagens dos cartões da lista."""
    total = 0
    for cartao in cartoes:
        total = total + cartao.viagens
    return total / len(cartoes)
```

**a)** Reescreve-a de forma idiomática, com anotações, no teu `bilheteira.py`. Com a lista vazia, a função devolve `None`, em vez de rebentar, e a docstring diz isso. Os casos:

- os três cartões dão a média 4.0;
- só o cartão 4444, com 7 viagens, dá 7.0;
- dois cartões, com 1 e 2 viagens, dão 1.5;
- a lista vazia dá `None`.

**b)** Escreve a função `texto_da_media(cartoes)`, que usa a `media_de_viagens` e devolve a média num texto, com uma casa decimal. Os casos:

- os três cartões dão `"Média: 4.0 viagens"`;
- três cartões, com 1, 1 e 2 viagens, dão `"Média: 1.3 viagens"`;
- dois cartões sem viagens dão `"Média: 0.0 viagens"`;
- a lista vazia dá `"Sem cartões, não há média."`.

Rever: [Os casos vazios precisam de guarda](02-python-idiomatico-e-contratos.md#os-casos-vazios-precisam-de-guarda), [Anotações com listas e com None](02-python-idiomatico-e-contratos.md#anotações-com-listas-e-com-none) e [As f-strings formatam números e colunas](02-python-idiomatico-e-contratos.md#as-f-strings-formatam-números-e-colunas).

<details>
<summary>Pista</summary>

Na alínea a), corre a versão do colega com a lista vazia, para veres onde rebenta, e pensa na anotação do retorno: a função devolve sempre um número? Na b), uma média de 0.0 conta como verdadeira ou como falsa?

</details>

### Exercício 7: O cartão mais cheio

As duas funções ficam no `bilheteira.py`, com anotações, e usam uma lambda como chave.

**a)** A `mais_cheio(cartoes)` devolve o cartão com mais viagens. Os casos:

- dos três cartões, é o 2222;
- com o 1111 e o 2222, os dois com 5 viagens, é o primeiro da lista;
- a lista vazia dá `None`.

**b)** A `por_ordem_de_viagens(cartoes)` devolve uma lista nova com os números dos cartões, do que tem menos viagens para o que tem mais. Os casos:

- os três cartões dão `[3333, 1111, 2222]`, e a lista original não muda;
- com as mesmas viagens, fica a ordem da lista;
- a lista vazia dá `[]`.

Rever: [Uma lambda é uma função numa só expressão](02-python-idiomatico-e-contratos.md#uma-lambda-é-uma-função-numa-só-expressão) e [Os casos vazios precisam de guarda](02-python-idiomatico-e-contratos.md#os-casos-vazios-precisam-de-guarda).

<details>
<summary>Pista</summary>

Na alínea a), é o mesmo problema da escolha do líder, no exemplo guiado do guia. Na b), faz uma coisa de cada vez: primeiro a lista dos cartões por ordem, e depois os números dela.

</details>

### Exercício 8: O cartão que tem menos

A bilheteira quer saber que cartão tem menos viagens, para avisar o dono. Um colega escreveu esta função, para uma lista com um cartão ou mais:

```python
def aviso_do_mais_vazio(cartoes):
    """Devolve um texto com o cartão que tem menos viagens."""
    menos = cartoes[0]
    for cartao in cartoes:
        if cartao.viagens < menos.viagens:
            menos = cartao
    return f"O cartão {cartao.numero} é o que tem menos: {menos.viagens} viagens."
```

Com os três cartões, devolve `"O cartão 3333 é o que tem menos: 0 viagens."`, e está certo. Com os mesmos três pela ordem contrária, o 3333, o 2222 e o 1111, devia devolver o mesmo texto, e não devolve. Também não dá erro nenhum.

Copia a função para o fim do teu `bilheteira.py`, escreve os testes das duas ordens e vê falhar o segundo. Só depois corrige a causa, e junta à função as anotações.

No fim do `bilheteira.py`, escreve o relatório do erro em três linhas de comentário: `# Caso:`, com o que devia dar e o que deu, `# Causa:` e `# Mudei:`.

Rever: [O âmbito: onde cada nome existe](02-python-idiomatico-e-contratos.md#o-âmbito-onde-cada-nome-existe).

<details>
<summary>Pista</summary>

A última linha da função corre depois do ciclo. Que cartão está em cada um dos dois nomes que ela usa, nessa altura?

</details>

## Desafios

### Desafio 1: A tabela da bilheteira

Escreve no `bilheteira.py` a função `linhas_da_tabela(cartoes)`, que devolve uma lista de textos, um por cartão, do que tem menos viagens para o que tem mais. Cada texto tem o número do cartão encostado à esquerda, num espaço de 8 caracteres, e as viagens encostadas à direita, num espaço de 4. Com os três cartões, o `print` de cada linha mostra:

```text
3333       0
1111       2
2222      10
```

Escreve os testes, também o da lista vazia.

Rever: [As f-strings formatam números e colunas](02-python-idiomatico-e-contratos.md#as-f-strings-formatam-números-e-colunas) e [Uma lambda é uma função numa só expressão](02-python-idiomatico-e-contratos.md#uma-lambda-é-uma-função-numa-só-expressão).

### Desafio 2: O total por número

A bilheteira juntou as listas de duas máquinas, e há dois cartões com o mesmo número. A função `total_por_numero(cartoes)` devolve um dicionário com a soma das viagens de cada número. Com o 1111, com 2 viagens, o 2222, com 10, e outro 1111, com 3, dá `{1111: 5, 2222: 10}`. Um colega propõe esta linha:

```python
return {cartao.numero: cartao.viagens for cartao in cartoes}
```

No `respostas.md`, diz o que a linha dá com esses três cartões, e porquê. Depois, escreve a tua versão e os testes, também o da lista vazia.

Rever: [Uma list comprehension constrói uma lista](02-python-idiomatico-e-contratos.md#uma-list-comprehension-constrói-uma-lista).

<details>
<summary>Pista</summary>

Uma comprehension olha para um cartão de cada vez. Esta soma precisa de se lembrar de quê?

</details>

## Critérios de conclusão

- Todos os métodos do `Cartao` e todas as funções do `bilheteira.py` têm docstring e anotações.
- O `test_cartao.py` e o `test_bilheteira.py` têm os casos que cada exercício pede, e `python3 -m pytest` passa sem falhas.
- O `bilheteira.py` tem o relatório do exercício 8, em três linhas.
- O `respostas.md` tem as respostas dos exercícios 1 e 5.
- O `python3 cartao.py` mostra as mesmas seis linhas de antes.

![Rodapé](../../imagens/rodape.png)
