![Cabeçalho](../../imagens/cabecalho.png)

# Iteração, geração e dinamismo proporcional

Neste guia, pões o combate do ginásio Pokémon a andar um turno de cada vez. Vês o que o `for` faz por dentro e escreves um gerador, que só calcula o valor seguinte quando lho pedem. Escreves também um decorador teu, que regista cada ataque. No fim, ficas a reconhecer três ferramentas que vais encontrar no código de outras pessoas: as metaclasses, o código que gera código e as corrotinas.

Este guia usa os decoradores do guia 03, os níveis do registo do guia 04, e as list comprehensions e o operador condicional do guia 02. Rever: [O que faz a arroba](../03-objetos-e-composicao.md#o-que-faz-a-arroba), [Quem configura é o programa](../04-excecoes-depuracao-e-logging.md#quem-configura-é-o-programa), [Uma list comprehension constrói uma lista](02-python-idiomatico-e-contratos.md#uma-list-comprehension-constrói-uma-lista) e [O operador condicional escolhe um de dois valores](02-python-idiomatico-e-contratos.md#o-operador-condicional-escolhe-um-de-dois-valores). Para praticar: [laboratório](06-iteracao-e-geradores-laboratorio.md) e [ficha de exercícios](06-iteracao-e-geradores-exercicios.md).

## Neste guia

1. [Parte 1: Percorrer com for](#parte-1-percorrer-com-for)
2. [Parte 2: Geradores](#parte-2-geradores)
3. [Parte 3: Decoradores e gestores de contexto](#parte-3-decoradores-e-gestores-de-contexto)
4. [Parte 4: O programa olha para si próprio](#parte-4-o-programa-olha-para-si-próprio)
5. [Exemplo guiado: o combate turno a turno](#exemplo-guiado-o-combate-turno-a-turno)

## Parte 1: Percorrer com for

### O for pede os valores um a um

O `for` percorre uma lista, um texto, um `range` ou as chaves de um dicionário. Até aqui, não precisaste de saber como é que ele vai buscar cada valor. No ginásio, isso passa a fazer falta. Se escreveres `for pokemon in ash`, com o treinador, o Python responde `TypeError: 'Treinador' object is not iterable`, que quer dizer "o objeto Treinador não é iterável".

Um **iterável** é um objeto que se pode percorrer com `for`, como uma lista. O `for` não percorre o iterável diretamente. Pede-lhe um **iterador**, um objeto que entrega os valores um de cada vez e se lembra de onde vai.

O Python tem duas funções para isto. O `iter(iteravel)` pede um iterador ao iterável. O `next(iterador)` pede ao iterador o valor seguinte, com o método `__next__` dele. Quando já não há valores, o `next` lança a exceção `StopIteration`, que quer dizer "paragem da iteração".

Os programas deste guia correm numa pasta nova, `geradores-do-ginasio`, fora da pasta do repositório dos alunos. Cria-a e copia para lá o `pokemon.py`, o `erros.py` e o `ginasio.py` da pasta [06-iteracao-e-geradores](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/) dos exemplos, que já têm tudo o que o guia mostra. Abre a pasta no VS Code, para o terminal abrir nela.

```python
# iterar.py: o que o for faz, escrito à mão com iter e next.
equipa = ["Charmander", "Bulbasaur", "Squirtle"]
iterador = iter(equipa)
print(next(iterador))
print(next(iterador))
print(next(iterador))
print(next(iterador))
```

```text
Charmander
Bulbasaur
Squirtle
Traceback (most recent call last):
  File "iterar.py", line 7, in <module>
    print(next(iterador))
          ~~~~^^^^^^^^^^
StopIteration
```

No teu computador, a linha `File` mostra o caminho completo do ficheiro. Conforme a versão do Python, a linha dos `~` e `^` pode não aparecer.

Cada `next` avança o iterador uma posição. A tabela segue as quatro chamadas:

| Linha | O que o `next` devolve | Onde fica o iterador |
| --- | --- | --- |
| 4 | `"Charmander"` | depois do Charmander |
| 5 | `"Bulbasaur"` | depois do Bulbasaur |
| 6 | `"Squirtle"` | no fim da lista |
| 7 | nada: lança `StopIteration` | no fim da lista |

O `for` faz exatamente isto. Escrito à mão, o `for nome in equipa:` com um `print(nome)` lá dentro fica assim:

```python
iterador = iter(equipa)
while True:
    try:
        nome = next(iterador)
    except StopIteration:
        break
    print(nome)
```

Antes da primeira volta, o `for` chama o `iter`. Em cada volta, chama o `next` e guarda o valor na variável do ciclo. Quando o `next` lança `StopIteration`, o `for` apanha a exceção e acaba, sem nada no ecrã. É por isso que nunca a viste num `for`.

```mermaid
sequenceDiagram
    participant F as for nome in equipa
    participant L as lista equipa
    participant I as iterador
    F->>L: iter(equipa)
    L-->>F: um iterador novo
    F->>I: next
    I-->>F: "Charmander"
    F->>I: next
    I-->>F: "Bulbasaur"
    F->>I: next
    I-->>F: "Squirtle"
    F->>I: next
    I-->>F: StopIteration, e o for acaba
```

Uma lista é um iterável, mas não é um iterador: não sabe onde vai. Por isso, `next(equipa)`, com a lista, dá `TypeError: 'list' object is not an iterator`, "o objeto lista não é um iterador". O `next` recebe sempre o que o `iter` devolveu.

Com uma lista vazia, o primeiro `next` já lança o `StopIteration`. É por isso que um `for` sobre uma lista vazia não corre nenhuma vez, e não dá erro.

<details>
<summary>Para ires mais longe: dois iteradores da mesma lista</summary>

Cada `iter(equipa)` devolve um iterador novo, que começa no início da lista. Dois iteradores da mesma lista não se atrapalham: cada um guarda a sua posição. É por isso que dois `for` seguidos sobre a mesma lista a percorrem os dois do princípio ao fim.

</details>

### Um objeto que se percorre com for

No ginásio, quem quer percorrer a equipa de um treinador escreve `for pokemon in ash.equipa`. Para isso, tem de saber que o treinador guarda os Pokémon num atributo chamado `equipa`, e que esse atributo é uma lista. Seria mais simples escrever `for pokemon in ash`, como se o treinador fosse a própria equipa.

O combinado entre o `for` e os objetos chama-se **protocolo de iteração**. Quando o `iter` recebe um objeto, chama o método `__iter__` desse objeto, e é esse método que devolve o iterador. Os métodos com dois sublinhados de cada lado, como o `__init__`, são métodos que o próprio Python chama, numa altura certa.

Uma classe passa a ser iterável quando tem um método `__iter__` que devolve um iterador. Quando a classe guarda os valores numa lista, a forma mais curta é pedir o iterador à própria lista. É o que faz o `Treinador`, no `ginasio.py` da versão 06:

```python
    def __iter__(self) -> Iterator[Pokemon]:
        """Devolve um iterador da equipa: é o que deixa escrever for pokemon in treinador."""
        return iter(self.equipa)
```

A anotação `Iterator[Pokemon]` diz que o método devolve um iterador que entrega Pokémon. O `Iterator` importa-se do módulo `typing`, como o `Optional`: `from typing import Iterator, Optional`.

Este programa, na pasta `geradores-do-ginasio`, percorre o Ash com `for`:

```python
# percorrer.py: um treinador percorre-se com for, porque tem o __iter__.
from ginasio import Treinador
from pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

charmander = PokemonFogo("Charmander", 90, 40)
ash = Treinador.com_equipa("Ash", [charmander, PokemonPlanta("Bulbasaur", 110, 25, 20)])
for pokemon in ash:
    print(pokemon.nome, pokemon.vida)
print(charmander in ash)
print(PokemonAgua("Squirtle", 100, 30) in ash)
```

```text
Charmander 90
Bulbasaur 110
True
False
```

O `for` chama o `__iter__` do Ash, recebe o iterador da lista e percorre a equipa pela ordem da captura. O `in` também passou a funcionar com o treinador: percorre-o à procura do objeto pedido. O Charmander está na equipa; o Squirtle, criado na própria linha, não está. Com um treinador sem Pokémon, o `for` não corria nenhuma vez, como com uma lista vazia.

Dentro da classe, o próprio treinador é o `self`. Por isso, o `pokemons_com_vida` pode percorrer o `self`, em vez do `self.equipa`:

```python
    def pokemons_com_vida(self) -> list[Pokemon]:
        """Devolve uma lista nova com os Pokémon da equipa que ainda podem lutar."""
        # O for percorre o próprio treinador, que entrega a equipa pelo __iter__.
        return [pokemon for pokemon in self if pokemon.vida > 0]
```

O erro mais comum é devolver a lista em vez de um iterador, com `return self.equipa`. O `for` rebenta com `TypeError: iter() returned non-iterator of type 'list'`, que quer dizer "o iter devolveu uma coisa que não é um iterador, do tipo lista". A lista é iterável, mas o `__iter__` tem de devolver um iterador, e por isso o `iter(...)` à volta faz falta.

<details>
<summary>Para ires mais longe: um iterador escrito à mão</summary>

O protocolo tem uma segunda metade, a do iterador. Um iterador tem o método `__next__`, que o `next` chama, e um `__iter__` que se devolve a si próprio. Este iterador conta de 1 até um número:

```python
# contagem.py: um iterador escrito à mão, com o __iter__ e o __next__.
class Contagem:
    """Iterador: entrega os números de 1 até ao fim, um de cada vez."""

    def __init__(self, fim):
        """Guarda o último número e começa antes do primeiro."""
        self.fim = fim
        self.atual = 0

    def __iter__(self):
        """Um iterador devolve-se a si próprio."""
        return self

    def __next__(self):
        """Entrega o número seguinte, ou lança StopIteration depois do último."""
        if self.atual == self.fim:
            raise StopIteration
        self.atual = self.atual + 1
        return self.atual


for numero in Contagem(3):
    print(numero)
```

O `for` escreve 1, 2 e 3. Para uma coisa tão simples, são três métodos e dois atributos. A parte 2 mostra uma forma muito mais curta de fazer o mesmo.

</details>

## Parte 2: Geradores

### Uma função com yield é um gerador

Um iterador escrito à mão é uma classe, com o `__next__` e um atributo que guarda onde vai. Para o combate turno a turno, esse atributo teria de guardar o número do turno e quem ataca a seguir. Há uma forma mais curta de produzir valores um de cada vez: uma função que para a meio e continua depois.

Um **gerador** é uma função que tem a palavra `yield`, que quer dizer "entregar", no corpo. Chamar essa função não corre o corpo: devolve um objeto gerador, que é um iterador. Chama-se gerador à função e também ao objeto que ela devolve. Cada `next` corre o corpo até ao `yield` seguinte, entrega o valor escrito a seguir ao `yield` e deixa a função em pausa nessa linha, com as variáveis como estavam. O `next` seguinte continua dali. Quando o corpo chega ao fim, ou a um `return`, o gerador lança `StopIteration`.

```python
# chamada.py: um gerador que chama os Pokémon ao campo, um de cada vez.
def chamar_ao_campo(equipa):
    """Gerador: entrega os nomes da equipa, um de cada vez, e diz o que está a fazer."""
    print("(o gerador começa)")
    for nome in equipa:
        print(f"(o gerador vai chamar {nome})")
        yield nome
    print("(o gerador chega ao fim)")


chamada = chamar_ao_campo(["Charmander", "Bulbasaur"])
print("Gerador criado.")
print(next(chamada))
print("Entre dois pedidos, o gerador está parado.")
print(next(chamada))
for nome in chamada:
    print(nome)
print("Fim do programa.")
```

O que aparece primeiro: `Gerador criado.` ou `(o gerador começa)`?

```text
Gerador criado.
(o gerador começa)
(o gerador vai chamar Charmander)
Charmander
Entre dois pedidos, o gerador está parado.
(o gerador vai chamar Bulbasaur)
Bulbasaur
(o gerador chega ao fim)
Fim do programa.
```

Aparece primeiro `Gerador criado.`. A linha `chamada = chamar_ao_campo(...)` não correu nenhuma linha do corpo. Só o primeiro `next` pôs o gerador a correr. A tabela segue cada pedido:

| Pedido | O que corre no gerador | O que entrega |
| --- | --- | --- |
| `chamar_ao_campo(...)` | nada | o objeto gerador |
| 1.º `next` | do início até ao primeiro `yield` | `"Charmander"` |
| 2.º `next` | do `yield` até ao `yield` da volta seguinte do `for` de dentro | `"Bulbasaur"` |
| o `for` do fim pede o 3.º | do `yield` até ao fim da função | nada: `StopIteration`, e o `for` acaba |

O `for` do fim não escreveu nenhum nome. Quando pediu o primeiro valor, o gerador já tinha entregado os dois, e acabou. O gerador não volta ao princípio: continua sempre de onde parou.

```mermaid
stateDiagram-v2
    state "criado, sem ter corrido nada" as criado
    state "a correr" as correr
    state "em pausa no yield" as pausa
    state "acabado" as acabado
    [*] --> criado: chamar a função
    criado --> correr: next
    correr --> pausa: o yield entrega um valor
    pausa --> correr: next
    correr --> acabado: fim do corpo ou return
    acabado --> [*]: StopIteration
```

Um gerador começa parado. Cada `next` põe-no a correr até ao `yield` seguinte, onde fica em pausa. Quando um pedido o leva ao fim do corpo ou a um `return`, o gerador acaba, e é esse pedido que recebe o `StopIteration`. Os seguintes também.

Outra forma de veres a pausa é comparar o `yield` com um `return`, no mesmo sítio do `for`. A tabela mostra três pedidos seguidos a cada versão. Ao `return` chama-se a função três vezes, e ao gerador faz-se três vezes `next`:

| Pedido | Com `return nome` dentro do `for` | Com `yield nome` dentro do `for` |
| --- | --- | --- |
| 1.º | `"Charmander"`, e a função acaba | `"Charmander"`, e a função fica em pausa |
| 2.º | `"Charmander"` outra vez, porque recomeça do início | `"Bulbasaur"`, porque continua de onde parou |
| 3.º | `"Charmander"` outra vez | `StopIteration`, porque já não há nomes |

O `return` esquece tudo. O `yield` guarda o que a função sabe: o `nome`, e em que volta do `for` ia.

Com uma equipa vazia, o gerador não encontra nenhum `yield`. O primeiro `next` corre o corpo até ao fim e recebe logo o `StopIteration`.

### Um gerador só trabalha quando lhe pedem

Uma função que devolve uma lista faz todo o trabalho antes de entregar o primeiro valor. Se quem a chama só precisar dos primeiros valores, o resto foi calculado para nada. Neste programa, o Charmander procura o primeiro alvo contra o qual tira mais do que o seu ataque. A procura faz-se duas vezes: com os danos numa lista e com os danos num gerador.

```python
# preguica.py: a lista calcula tudo antes; o gerador calcula só o que se pede.
from pokemon import PokemonAgua, PokemonFogo, PokemonPlanta


def danos_em_lista(atacante, alvos):
    """Devolve a lista dos danos do atacante contra cada alvo, todos já calculados."""
    danos = []
    for alvo in alvos:
        print(f"  (a calcular o dano contra {alvo.nome})")
        danos.append(atacante.calcular_dano(alvo))
    return danos


def danos_em_gerador(atacante, alvos):
    """Gerador: entrega o dano do atacante contra cada alvo, um de cada vez."""
    for alvo in alvos:
        print(f"  (a calcular o dano contra {alvo.nome})")
        yield atacante.calcular_dano(alvo)


charmander = PokemonFogo("Charmander", 90, 40)
alvos = [PokemonAgua("Squirtle", 100, 30), PokemonPlanta("Bulbasaur", 110, 25, 20), PokemonFogo("Vulpix", 80, 30)]
print("Com a lista:")
for dano in danos_em_lista(charmander, alvos):
    if dano > charmander.ataque:
        print(f"Encontrado: dano {dano}.")
        break
print("Com o gerador:")
for dano in danos_em_gerador(charmander, alvos):
    if dano > charmander.ataque:
        print(f"Encontrado: dano {dano}.")
        break
```

```text
Com a lista:
  (a calcular o dano contra Squirtle)
  (a calcular o dano contra Bulbasaur)
É super eficaz!
  (a calcular o dano contra Vulpix)
Encontrado: dano 80.
Com o gerador:
  (a calcular o dano contra Squirtle)
  (a calcular o dano contra Bulbasaur)
É super eficaz!
Encontrado: dano 80.
```

As duas procuras encontram o Bulbasaur, contra quem o fogo tira o dobro. O que muda é quando se calcula cada dano:

| Alvo | Com a lista | Com o gerador |
| --- | --- | --- |
| Squirtle | antes de o `for` começar | na 1.ª volta do `for` |
| Bulbasaur | antes de o `for` começar | na 2.ª volta, em que o `break` acaba a procura |
| Vulpix | antes de o `for` começar, para nada | nunca: ninguém o pediu |

Calcular cada valor só quando alguém o pede chama-se **avaliação preguiçosa**. Um gerador é preguiçoso: o trabalho de cada valor acontece no momento do `next`, e o que ninguém pede nunca é feito. Se nenhum alvo servisse, os dois calculavam os três danos: a preguiça só poupa o que não se chega a pedir.

A preguiça conta quando cada valor custa a calcular, quando há muitos valores ou quando não se sabe quantos vão ser. No combate, conta sobretudo o último caso: ninguém sabe à partida quantos turnos vai ter. E cada turno é um ataque, que muda a vida dos Pokémon. Uma lista de turnos fazia o combate todo antes de se poder ver o primeiro turno.

### Uma expressão geradora

Para somar a vida da equipa do Ash, uma list comprehension dentro do `sum`, `sum([pokemon.vida for pokemon in ash])`, constrói uma lista inteira só para a somar e a deitar fora a seguir. O `sum` não precisa da lista: precisa dos valores, um de cada vez.

Uma **expressão geradora** escreve-se como uma comprehension, com parênteses curvos em vez de retos, e dá um gerador em vez de uma lista. Quando é o único argumento de uma função, chegam os parênteses da chamada: `sum(pokemon.vida for pokemon in ash)`. O `any` e o `all` também recebem iteráveis. O `any` dá `True` se algum valor for verdadeiro, e o `all` só se todos forem.

```python
# expressao.py: somar e perguntar sobre a equipa sem construir listas.
from ginasio import Treinador
from pokemon import PokemonFogo, PokemonPlanta

ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 0, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)])
print(sum(pokemon.vida for pokemon in ash))
print(any(pokemon.vida == 0 for pokemon in ash))
print(all(pokemon.vida > 0 for pokemon in ash))
vidas = (pokemon.vida for pokemon in ash)
print(type(vidas).__name__)
```

```text
110
True
False
generator
```

A vida da equipa soma 110, porque o Charmander está KO. Há um Pokémon com vida 0, e por isso o `any` dá `True` e o `all` dá `False`. A última linha confirma que a expressão entre parênteses é um gerador.

Com uma equipa vazia, o `sum` dá 0 e o `any` dá `False`. O `all` dá `True`, o que engana à primeira vista: não há nenhum Pokémon que falhe a condição.

A diferença nota-se na memória. O `sys.getsizeof`, do módulo `sys`, diz quantos bytes ocupa um objeto. Este programa compara uma lista de um milhão de números com uma expressão geradora dos mesmos números:

```python
# memoria.py: um milhão de números numa lista e numa expressão geradora.
import sys

lista = [numero * 2 for numero in range(1000000)]
gerador = (numero * 2 for numero in range(1000000))
print(sys.getsizeof(lista))
print(sys.getsizeof(gerador))
print(sum(lista), sum(gerador))
print(sum(lista), sum(gerador))
```

```text
8448728
208
999999000000 999999000000
999999000000 0
```

A lista ocupa mais de 8 milhões de bytes, porque guarda o milhão de valores. O gerador ocupa 208 bytes, um número que muda com a versão do Python, porque só guarda onde vai e como calcula o valor seguinte. As duas somas da terceira linha são iguais.

A quarta linha mostra o erro mais comum com geradores: um gerador só se percorre uma vez.

| Pedido | A lista | O gerador |
| --- | --- | --- |
| Primeiro `sum` | percorre o milhão de valores | entrega o milhão de valores, um a um, e acaba |
| Segundo `sum` | percorre-os outra vez | já não tem nenhum para entregar, e a soma dá 0, sem erro nenhum |

Quando precisas dos valores mais do que uma vez, usa uma lista, ou cria o gerador outra vez.

### O itertools: contar sem fim e cortar

O combate não tem um número de turnos conhecido. Um `for numero in range(1, 100)` inventava um limite que as regras do jogo não têm. Faz falta um contador sem fim, e uma forma de ver só os primeiros valores de um gerador.

O módulo **`itertools`** da biblioteca padrão tem iteradores já feitos. Dois deles resolvem este problema. O `itertools.count(inicio)` conta a partir de `inicio`, sem fim. O `itertools.islice(iteravel, n)` entrega só os primeiros `n` valores do iterável, e para.

```python
# contar.py: o count conta sem fim, e o islice corta os primeiros valores.
import itertools

for numero in itertools.count(1):
    print(f"Turno {numero}")
    if numero == 3:
        break
primeiros = itertools.islice(itertools.count(1), 5)
print(type(primeiros).__name__)
print(list(primeiros))
```

```text
Turno 1
Turno 2
Turno 3
islice
[1, 2, 3, 4, 5]
```

O `count` nunca acaba sozinho: quem para o primeiro ciclo é o `break`. O `islice` também é preguiçoso, e os pedidos passam por ele:

| Momento | O que faz o `islice` | O que faz o `count` |
| --- | --- | --- |
| É criado | nada | nada |
| O `list` pede um valor, cinco vezes | pede um valor ao `count` e entrega-o | entrega 1, 2, 3, 4 e 5 |
| O `list` pede o sexto | diz que acabou, sem pedir nada ao `count` | nada: fica pronto para o 6 |

Se o iterável acabar antes, o `islice` entrega só os que houver, sem erro.

Como o `count` nunca acaba, nunca se escreve `list(itertools.count(1))`. A lista nunca fica completa, o programa não acaba e ocupa cada vez mais memória, até o parares com Ctrl+C.

<details>
<summary>Para ires mais longe: o cycle e o accumulate</summary>

O `itertools` tem mais iteradores. O `itertools.cycle(lista)` repete os valores da lista sem fim, e o `itertools.accumulate(valores)` entrega as somas acumuladas.

```python
# ciclo.py: o cycle repete uma lista sem fim, e o accumulate soma pelo caminho.
import itertools

atacantes = itertools.cycle(["Charmander", "Starmie"])
print([next(atacantes) for vez in range(5)])
print(list(itertools.accumulate([40, 70, 40])))
```

```text
['Charmander', 'Starmie', 'Charmander', 'Starmie', 'Charmander']
[40, 110, 150]
```

O `cycle` alterna os dois atacantes, como os turnos de um combate. O `accumulate` dá o dano total depois de cada ataque: 40, depois 40 mais 70, depois 40 mais 70 mais 40.

</details>

## Parte 3: Decoradores e gestores de contexto

### Um decorador com uma função de dentro

Queres uma linha no registo antes de cada ataque, de qualquer Pokémon, sem mexer no corpo do `atacar`. O decorador do guia 03, o `anunciar_definicao`, corria uma só vez, quando o `def` era lido, e devolvia a função igual. Para fazer alguma coisa em cada chamada, isso não chega.

A solução é o decorador devolver outra função, em vez da original. Essa função define-se dentro do decorador, e por isso chama-se **função de dentro**. É ela que fica com o nome do método. Em cada chamada, faz o trabalho a mais e chama a função original, de que se lembra, mesmo depois de o decorador ter acabado.

A regra tem três partes. O decorador recebe a função. Define a função de dentro, com os mesmos parâmetros, que faz o trabalho a mais e devolve o que a original devolver. E devolve a função de dentro. No `pokemon.py` da versão 06, o decorador escreve no registo com o `logger.debug`:

```python
import logging

# As constantes VIDA_MINIMA, VIDA_MAXIMA, ATAQUE_MINIMO e ATAQUE_MAXIMO ficam aqui.

logger = logging.getLogger(__name__)


def registar_ataque(metodo):
    """Decorador: devolve uma versão do método que escreve no registo antes de atacar.

    O metodo é o atacar(self, alvo) de um Pokémon. A função de dentro, que o
    decorador devolve, recebe os mesmos parâmetros, escreve a linha no registo
    e chama o método original, que continua a fazer o ataque.
    """
    def atacar_com_registo(self, alvo):
        """Escreve no registo quem ataca quem e faz o ataque."""
        logger.debug(f"{self.nome} ({self.vida}) vai atacar {alvo.nome} ({alvo.vida}).")
        # O método original corre aqui, com os mesmos argumentos.
        return metodo(self, alvo)
    return atacar_com_registo
```

Na classe `Pokemon`, o decorador fica por cima do `atacar`, cujo corpo não muda:

```python
    @registar_ataque
    def atacar(self, alvo: "Pokemon") -> None:
        """Ataca outro Pokémon e tira-lhe a vida calculada por calcular_dano."""
```

As classes de fogo, de água e de planta herdam o `atacar` da classe `Pokemon`, e só reescrevem o `calcular_dano`. Por isso, os ataques das quatro classes passam todos pela função de dentro. Este programa liga o nível `DEBUG` e faz dois ataques:

```python
# decorador.py: o atacar decorado escreve no registo antes de cada ataque.
import logging

from pokemon import PokemonAgua, PokemonFogo

logging.basicConfig(level=logging.DEBUG, format="[%(levelname)s] %(name)s: %(message)s")
charmander = PokemonFogo("Charmander", 90, 40)
squirtle = PokemonAgua("Squirtle", 100, 30)
charmander.atacar(squirtle)
squirtle.atacar(charmander)
```

```text
[DEBUG] pokemon: Charmander (90) vai atacar Squirtle (100).
Charmander ataca Squirtle e tira 40 de vida.
Squirtle tem 60/150 de vida.
[DEBUG] pokemon: Squirtle (60) vai atacar Charmander (90).
É super eficaz!
Squirtle ataca Charmander e tira 60 de vida.
Charmander tem 30/150 de vida.
```

Cada ataque começa pela linha do registo, com a vida dos dois antes do golpe, e segue como sempre. O nome do logger é `pokemon`, porque o logger foi criado no `pokemon.py`.

O decorador e a função de dentro correm em momentos diferentes:

| Momento | O que corre | Quantas vezes |
| --- | --- | --- |
| O Python lê a classe `Pokemon` | `atacar = registar_ataque(atacar)`, como viste no guia 03 | uma |
| `charmander.atacar(squirtle)` | o `atacar_com_registo`, com o `self` a ser o Charmander e o `alvo` o Squirtle | uma por ataque |

Depois da primeira linha, o nome `atacar` guarda o `atacar_com_registo`. É ele que escreve no registo e chama o `metodo`, o `atacar` original.

```mermaid
flowchart LR
    c["charmander.atacar(squirtle)"] --> d["atacar_com_registo(self, alvo)"]
    d --> r["1. logger.debug: quem ataca quem"]
    d --> m["2. metodo(self, alvo): o atacar original"]
    m --> a["o ataque: dano, vida e mensagens"]
```

A chamada ao `atacar` chega à função de dentro. Ela faz primeiro a linha do registo e, a seguir, chama o `atacar` original, que faz o ataque como antes.

Se o método original lançar uma exceção, ela atravessa a função de dentro e chega a quem chamou. As linhas da função de dentro que estiverem depois da chamada já não correm.

Quando o trabalho a mais vem depois da chamada, e não antes, guarda-se primeiro o que o método devolveu:

```python
        resultado = metodo(self, alvo)
        # Aqui o ataque já aconteceu.
        return resultado
```

Uma linha escrita a seguir a `return metodo(self, alvo)` nunca corria, e o Python não avisava.

Com o nível `INFO` da demonstração do `ginasio.py`, as linhas de `DEBUG` não aparecem, e a saída fica igual à da versão 02. Ficam no código, para quem as pedir na configuração.

<details>
<summary>Para ires mais longe: um decorador para qualquer função</summary>

A função de dentro do `registar_ataque` tem os parâmetros do `atacar`, `self` e `alvo`, e por isso só serve para métodos com estes dois parâmetros. Um decorador que sirva para qualquer função recebe os argumentos todos, sejam quantos forem, com `*args` e `**kwargs`, e passa-os à função original:

```python
def registar_chamada(funcao):
    """Decorador: escreve no registo o nome da função antes de cada chamada."""
    def funcao_com_registo(*args, **kwargs):
        """Escreve o nome da função e chama-a com os mesmos argumentos."""
        logger.debug(f"A chamar {funcao.__name__}.")
        return funcao(*args, **kwargs)
    return funcao_com_registo
```

O `*args` junta os argumentos sem nome num tuplo, um grupo de valores entre parênteses, e o `**kwargs` junta os argumentos com nome num dicionário. Na chamada, `funcao(*args, **kwargs)` volta a separá-los.

</details>

### Um gestor de contexto arruma no fim

Queres ver as linhas de `DEBUG` só durante um ataque, e voltar ao nível de antes no fim, mesmo que haja uma exceção a meio. Com o `try` e o `finally` do guia 04, funciona:

```python
principal = logging.getLogger()
nivel_antes = principal.level
principal.setLevel(logging.DEBUG)
try:
    charmander.atacar(squirtle)
finally:
    principal.setLevel(nivel_antes)
```

O `logging.getLogger()`, sem nome, devolve o logger principal, o que o `basicConfig` configura. O atributo `level` guarda o nível mínimo dele, e o método `setLevel` muda-o. O `finally` repõe o nível de antes, também quando o ataque acaba com uma exceção. O problema é que são seis linhas à volta de uma, e repetem-se iguais em cada sítio onde precisares do `DEBUG`.

Já usaste uma instrução que prepara e arruma sozinha: o `with`, no `with open(...)` dos ficheiros e no `with pytest.raises(...)` dos testes. O objeto que vem a seguir ao `with` é um **gestor de contexto**. O `with` pede-lhe que prepare o que for preciso à entrada do bloco, e que arrume à saída, também quando o bloco acaba com uma exceção.

A forma mais curta de escrever um gestor de contexto é um gerador com um só `yield`, decorado com o `@contextmanager`, do módulo `contextlib`. O que vem antes do `yield` corre à entrada do bloco. O bloco do `with` corre no sítio do `yield`. O que vem depois corre à saída, e um `try` com `finally` à volta do `yield` garante que corre sempre.

```python
# contexto.py: um gestor de contexto que mostra o DEBUG só dentro do bloco do with.
import logging
from contextlib import contextmanager

from pokemon import PokemonAgua, PokemonFogo


@contextmanager
def registo_em_debug():
    """Gestor de contexto: dentro do bloco do with, o registo mostra também o DEBUG."""
    principal = logging.getLogger()
    nivel_antes = principal.level
    principal.setLevel(logging.DEBUG)
    try:
        yield
    finally:
        # Corre sempre à saída do bloco, também quando lá dentro há uma exceção.
        principal.setLevel(nivel_antes)


logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(name)s: %(message)s")
charmander = PokemonFogo("Charmander", 90, 40)
squirtle = PokemonAgua("Squirtle", 100, 30)
with registo_em_debug():
    charmander.atacar(squirtle)
squirtle.atacar(charmander)
```

```text
[DEBUG] pokemon: Charmander (90) vai atacar Squirtle (100).
Charmander ataca Squirtle e tira 40 de vida.
Squirtle tem 60/150 de vida.
É super eficaz!
Squirtle ataca Charmander e tira 60 de vida.
Charmander tem 30/150 de vida.
```

Só o ataque do Charmander, dentro do bloco, tem a linha do registo. O `basicConfig` pôs o nível em `INFO`. O gestor guardou esse nível, ligou o `DEBUG` à entrada e repôs o `INFO` à saída, antes do ataque do Squirtle.

```mermaid
flowchart TD
    w["with registo_em_debug():"] --> e["antes do yield: guarda o nível e liga o DEBUG"]
    e --> b["o bloco do with: o ataque do Charmander"]
    b --> s["o finally, depois do yield: repõe o nível"]
    s --> f["a linha a seguir ao with: o ataque do Squirtle, sem DEBUG"]
```

O `with` corre a parte de antes do `yield`, depois o bloco, e por fim a parte do `finally`. O que muda com uma exceção no bloco:

| Parte | O bloco corre até ao fim | O bloco lança uma exceção |
| --- | --- | --- |
| Antes do `yield` | corre | corre |
| O bloco do `with` | corre todo | para na linha da exceção |
| O `finally` | corre | corre |
| A linha a seguir ao `with` | corre | não corre: a exceção sobe para quem chamou |

Sem o `try` e o `finally` à volta do `yield`, a arrumação saltava-se na coluna da direita, e o registo ficava em `DEBUG` até ao fim do programa. E o `with` leva a chamada, com os parênteses: `with registo_em_debug():`. Sem eles, dá erro, porque a função sozinha não é um gestor de contexto.

<details>
<summary>Para ires mais longe: um gestor de contexto escrito como classe</summary>

Por baixo, o `with` também segue um protocolo. À entrada do bloco, chama o método `__enter__` do gestor, e à saída chama o `__exit__`, com ou sem exceção. O mesmo gestor, escrito como uma classe:

```python
class RegistoEmDebug:
    """Gestor de contexto: dentro do bloco do with, o registo mostra também o DEBUG."""

    def __enter__(self):
        """Corre à entrada do bloco: guarda o nível e liga o DEBUG."""
        self.principal = logging.getLogger()
        self.nivel_antes = self.principal.level
        self.principal.setLevel(logging.DEBUG)

    def __exit__(self, tipo, erro, traceback):
        """Corre à saída do bloco, com ou sem exceção: repõe o nível."""
        self.principal.setLevel(self.nivel_antes)
```

Usa-se com `with RegistoEmDebug():`, com os parênteses, porque o `with` precisa de um objeto da classe. Os três parâmetros do `__exit__` recebem a exceção que acabou com o bloco, se houve alguma.

</details>

## Parte 4: O programa olha para si próprio

O dinamismo do nome deste tema é o programa olhar para os seus próprios objetos enquanto corre, e até mudá-los, como o decorador mudou o `atacar`. É proporcional quando se usa na medida certa: só quando o que se ganha compensa o código ficar mais difícil de ler.

### Introspeção: perguntar a um objeto o que ele é

Depois do decorador, o `atacar` que chamas já não é a função que escreveste. Como se confirma isso, sem abrir o ficheiro? E o ginásio aceita qualquer anunciador que tenha o método `anunciar`, pelo duck typing do guia 03. Como se pergunta a um objeto se tem um método, antes de o chamar?

Um programa que examina os seus próprios objetos enquanto corre faz **introspeção**. Pergunta-lhes de que classe são, que atributos e métodos têm, e que nome e que docstring têm as suas funções.

O Python tem funções para cada pergunta. O `type(objeto)` dá a classe, e o `isinstance(objeto, Classe)` confirma se o objeto é dessa classe ou de uma filha. O `hasattr(objeto, "nome")` diz se o objeto tem um atributo ou um método com esse nome, e o `getattr(objeto, "nome")` vai buscá-lo. Numa função, o `__name__` dá o nome e o `__doc__` dá a docstring.

```python
# introspecao.py: o programa pergunta aos seus objetos o que eles são.
from ginasio import Treinador
from pokemon import Pokemon, PokemonFogo

charmander = PokemonFogo("Charmander", 90, 40)
ash = Treinador.com_equipa("Ash", [charmander])
print(type(charmander).__name__, isinstance(charmander, Pokemon))
print(hasattr(ash, "__iter__"), hasattr(ash, "anunciar"))
for atributo in ["nome", "tipo", "vida", "ataque"]:
    print(atributo, getattr(charmander, atributo))
print(Pokemon.atacar.__name__)
print(Pokemon.atacar.__doc__)
```

```text
PokemonFogo True
True False
nome Charmander
tipo Fogo
vida 90
ataque 40
atacar_com_registo
Escreve no registo quem ataca quem e faz o ataque.
```

O Charmander é um `PokemonFogo` e, por herança, um `Pokemon`. O Ash tem o `__iter__`, mas não tem o `anunciar`, por isso não serve de anunciador. O ciclo do `getattr` escolhe o atributo enquanto o programa corre, a partir de um texto: é o que deixa escrever código que se adapta aos objetos que recebe.

As duas últimas linhas confirmam o que o decorador fez. O `atacar` da classe chama-se agora `atacar_com_registo`, e a docstring é a da função de dentro.

<details>
<summary>Para ires mais longe: o functools.wraps guarda o nome e a docstring</summary>

Um decorador pode copiar o nome e a docstring da função original para a função de dentro. Faz-se com outro decorador, o `functools.wraps`, posto por cima da função de dentro:

```python
import functools


def registar_ataque(metodo):
    """Decorador: devolve uma versão do método que escreve no registo antes de atacar."""
    @functools.wraps(metodo)
    def atacar_com_registo(self, alvo):
        """Escreve no registo quem ataca quem e faz o ataque."""
        logger.debug(f"{self.nome} ({self.vida}) vai atacar {alvo.nome} ({alvo.vida}).")
        return metodo(self, alvo)
    return atacar_com_registo
```

Com esta versão, `Pokemon.atacar.__name__` dá `atacar`, e o `__doc__` dá a docstring do `atacar` original.

</details>

### Metaclasses e código que gera código, para reconhecer

Em Python, tudo é um objeto, e as classes também. Um objeto tem uma classe, e uma classe também tem a sua: `type(PokemonFogo)` dá `<class 'type'>`. O `type` é a classe das classes, a que cria cada classe quando o Python lê um `class`. Uma classe cujos objetos são classes chama-se **metaclasse**. Escrever uma metaclasse muda a forma como as classes são criadas.

```python
# metaclasse.py: uma metaclasse que guarda o nome de cada classe criada com ela.
from pokemon import PokemonFogo


class RegistoDeTipos(type):
    """Metaclasse: cada classe criada com ela fica na lista criadas."""

    criadas = []

    def __new__(metaclasse, nome, bases, atributos):
        """Cria a classe, como o type faria, e guarda o nome dela."""
        classe = super().__new__(metaclasse, nome, bases, atributos)
        RegistoDeTipos.criadas.append(nome)
        return classe


class Tipo(metaclass=RegistoDeTipos):
    """Um tipo de Pokémon."""


class Gelo(Tipo):
    """O tipo gelo."""


class Pedra(Tipo):
    """O tipo pedra."""


print(type(PokemonFogo))
print(type(Gelo))
print(RegistoDeTipos.criadas)
```

```text
<class 'type'>
<class '__main__.RegistoDeTipos'>
['Tipo', 'Gelo', 'Pedra']
```

A `RegistoDeTipos` é filha de `type`. O método `__new__` corre de cada vez que uma classe é criada com ela: cria a classe, como o `type` faria, e guarda-lhe o nome. O Python entrega-lhe o nome da classe, as classes-mãe e o que está escrito no corpo dela. O `metaclass=RegistoDeTipos` diz que o `Tipo` é criado por ela, e as filhas do `Tipo` também. Nenhuma linha chama o `__new__`: corre sozinho quando o Python lê cada `class`.

O mesmo resultado obtinha-se com uma lista e uma linha `criadas.append("Gelo")` a seguir a cada classe, que qualquer pessoa percebe. No ginásio, uma metaclasse seria complexidade sem necessidade: nada no jogo pede que as classes se criem de outra maneira.

Ao lado das metaclasses está o **código que gera código**: um programa que escreve código enquanto corre. Já o usaste sem dar por isso. O `@dataclass` lê os campos do `Combate` e escreve o `__init__` por ti, como texto, que o Python executa. A introspeção mostra o resultado:

```python
# codigo_gerado.py: o __init__ que o @dataclass escreveu por ti.
import inspect

from ginasio import Combate

print(inspect.signature(Combate.__init__))
print(Combate("Ash", "Bulbasaur", "Ash"))
```

```text
(self, desafiante: str, pokemon_desafiante: str, vencedor: str) -> None
Combate(desafiante='Ash', pokemon_desafiante='Bulbasaur', vencedor='Ash')
```

O `inspect.signature` mostra os parâmetros de uma função. Este `__init__` não está no `ginasio.py`: foi o `@dataclass` que o escreveu, a partir dos três campos.

| Ferramenta | O que ganhas | O que custa |
| --- | --- | --- |
| Metaclasse | Uma regra que vale sozinha para todas as classes de uma família | Pouca gente a percebe, e o que ela faz não se vê no código das classes |
| Código que gera código | Menos código repetido, como os construtores das dataclasses | O código que corre não está no ficheiro, e um erro aparece longe da causa |

As duas ferramentas aparecem sobretudo dentro de bibliotecas, como as dataclasses, o pytest ou a FastAPI. Quem usa a biblioteca ganha código mais curto, e quem a escreve paga o custo uma vez. Nos teus programas, uma função, uma classe ou um decorador resolvem quase sempre o problema, e toda a gente os lê.

### Corrotinas, async e await, para reconhecer

Um programa passa muito tempo à espera: de uma resposta pela rede, de um ficheiro ou de um temporizador. Enquanto espera, não faz mais nada. Se tiver duas esperas, faz uma e depois a outra, e os tempos somam-se.

Uma **corrotina** é uma função escrita com `async def`, que pode ficar em pausa à espera de alguma coisa. Como um gerador, chamá-la não corre o corpo: dá um objeto corrotina. Lá dentro, o `await`, "aguardar", põe a corrotina em pausa até a espera acabar. Durante a pausa, o módulo `asyncio`, da biblioteca padrão, corre outras corrotinas.

```python
# corrotina.py: dois treinos que esperam ao mesmo tempo.
import asyncio
import time


async def treinar(nome, segundos):
    """Corrotina: um treino que demora os segundos dados, quase todos à espera."""
    print(f"{nome} começa a treinar.")
    await asyncio.sleep(segundos)
    print(f"{nome} acabou de treinar.")


async def treinar_os_dois():
    """Corrotina: põe os dois treinos em andamento e espera pelos dois."""
    await asyncio.gather(treinar("Charmander", 2), treinar("Bulbasaur", 1))


inicio = time.perf_counter()
asyncio.run(treinar_os_dois())
print(f"Demorou {round(time.perf_counter() - inicio)} segundos.")
```

```text
Charmander começa a treinar.
Bulbasaur começa a treinar.
Bulbasaur acabou de treinar.
Charmander acabou de treinar.
Demorou 2 segundos.
```

O `asyncio.run` corre a corrotina principal, e o `asyncio.gather` põe as duas a correr juntas. O Charmander começa e fica à espera no `await`. Durante essa espera, o Bulbasaur começa e fica também à espera. O Bulbasaur acaba primeiro, porque esperava menos. O total são 2 segundos, e não os 3 da soma, porque as duas esperas aconteceram ao mesmo tempo.

```mermaid
gantt
    title Os dois treinos ao longo do tempo, em segundos
    dateFormat X
    axisFormat %S
    section Charmander
    À espera no await : 0, 2s
    section Bulbasaur
    À espera no await : 0, 1s
```

As duas esperas começam no segundo 0. A do Bulbasaur acaba no segundo 1, e a do Charmander no segundo 2. Como se sobrepõem, o programa acaba no segundo 2.

Várias tarefas que avançam no mesmo intervalo de tempo, alternando nos pontos de espera, chamam-se **concorrência**. As duas corrotinas não correm ao mesmo tempo em dois processadores: revezam-se, e cada uma cede a vez no `await`. É útil num programa que espera muitas coisas, como um programa web que responde a muitos pedidos. A FastAPI, uma biblioteca para programas web em Python, aceita funções escritas com `async def`.

Uma corrotina chamada sem `await` nunca corre. Com `treinar("Charmander", 2)` sozinho numa linha, nada aparece no ecrã, e o Python avisa com `RuntimeWarning: coroutine 'treinar' was never awaited`, "a corrotina nunca foi aguardada".

### Iterador, gerador, corrotina e metaclasse lado a lado

O iterador, o gerador, a corrotina e a metaclasse confundem-se, porque todos mudam o momento em que o código corre. A tabela junta o que os distingue:

| | Como se reconhece | Para que serve | Quando corre |
| --- | --- | --- | --- |
| Iterador | Tem o `__next__`, e o `iter` devolve-o | Entregar valores um a um | Em cada `next`, que o `for` faz por ti |
| Gerador | Um `def` com `yield` | Produzir cada valor só quando é pedido | Até ao `yield` seguinte, em cada `next` |
| Corrotina | Um `async def`, com `await` | Esperar várias coisas ao mesmo tempo | Até ao `await` seguinte, quando o `asyncio` lhe dá a vez |
| Metaclasse | Uma classe filha de `type`, usada com `metaclass=` | Mudar a forma como as classes são criadas | Uma vez, quando cada classe é definida |

O gerador e a corrotina ficam os dois em pausa a meio e continuam depois. A pausa do gerador entrega um valor a quem o pediu. A da corrotina serve para esperar, e deixa outras correr entretanto. A metaclasse não faz pausas: trabalha uma vez, quando a classe nasce, como um decorador por cima de uma classe.

## Exemplo guiado: o combate turno a turno

### O problema

Na versão 02 do ginásio, o `combater` faz o combate todo num ciclo `while True`:

```python
        while True:
            atacante.atacar(defensor)
            if defensor.vida == 0:
                vencedor = desafiante
                break
            defensor.atacar(atacante)
            if atacante.vida == 0:
                vencedor = self.lider
                break
```

Assim, não se consegue ver o combate um turno de cada vez, numerar os turnos, nem parar ao fim de dois turnos para ver como ficaram os Pokémon. Tudo isso obrigava a mudar o `combater`.

A solução é um gerador, o método `turnos(atacante, defensor)` do `Ginasio`, que faz um ataque por cada pedido e entrega o turno. O `combater` passa a pedir os turnos ao gerador, até ele acabar. A saída de `python3 ginasio.py` tem de ficar igual, e os 22 testes da versão 02 têm de continuar a passar.

### O que o gerador promete

Antes do código, a promessa, na assinatura e na docstring:

```python
    def turnos(self, atacante: Pokemon, defensor: Pokemon) -> Iterator[tuple[int, Pokemon, Pokemon]]:
        """Gerador: faz o combate um turno de cada vez, a começar pelo atacante.

        Em cada turno, um Pokémon ataca o outro, e o gerador entrega um tuplo
        (número do turno, quem atacou, quem foi atacado). Acaba quando o
        atacado fica KO. Criar o gerador não faz nenhum ataque: cada turno só
        acontece quando alguém pede o seguinte, com next ou com um for.
        """
```

Cada turno entrega três valores juntos, num tuplo. Um **tuplo** é um grupo de valores entre parênteses, separados por vírgulas, como `(1, charmander, starmie)`. É o que um `return` com dois valores devolve. A anotação `Iterator[tuple[int, Pokemon, Pokemon]]` diz que o gerador entrega tuplos com um número e dois Pokémon.

### Alternar os turnos

Os turnos contam-se com o `itertools.count(1)`, porque o combate não tem um número de turnos conhecido. Nos turnos ímpares ataca o atacante, e nos pares o defensor. Um número é ímpar quando o resto da divisão por 2, o `numero % 2`, é 1. Com o operador condicional, a mesma linha escolhe os dois Pokémon:

```python
        # O itertools.count(1) conta 1, 2, 3, ... sem fim: é o return que para.
        for numero in itertools.count(1):
            # Nos turnos ímpares ataca o atacante; nos pares, o defensor.
            quem, alvo = (atacante, defensor) if numero % 2 == 1 else (defensor, atacante)
            quem.atacar(alvo)
            yield numero, quem, alvo
```

O operador condicional devolve um de dois tuplos, e a linha `quem, alvo = ...` desfaz o tuplo escolhido: o primeiro valor vai para `quem`, e o segundo para `alvo`. O `yield` vem depois do ataque, para entregar um turno que já aconteceu. A seguir ao `yield` escrevem-se os três valores, e o Python junta-os num tuplo.

O `ginasio.py` da versão 06 também tem o `import itertools`, no início, e o `Iterator`, na linha do `typing`. Para ver o que esta versão faz, ainda sem nada que a pare, este programa copia o mesmo corpo para um gerador fora do ginásio. Depois, pede-lhe seis turnos, um de cada vez:

```python
# sem_paragem.py: o corpo do turnos num gerador à parte, ainda sem o return.
import itertools

from pokemon import PokemonAgua, PokemonFogo


def turnos_sem_paragem(atacante, defensor):
    """Gerador: os turnos do combate, como no turnos, mas sem a linha que para no KO."""
    for numero in itertools.count(1):
        quem, alvo = (atacante, defensor) if numero % 2 == 1 else (defensor, atacante)
        quem.atacar(alvo)
        yield numero, quem, alvo


charmander = PokemonFogo("Charmander", 90, 40)
starmie = PokemonAgua("Starmie", 90, 35)
turnos = turnos_sem_paragem(charmander, starmie)
for vez in range(6):
    numero, quem, alvo = next(turnos)
    print(f"-- turno {numero}: {quem.nome} contra {alvo.nome}")
```

```text
Charmander ataca Starmie e tira 40 de vida.
Starmie tem 50/150 de vida.
-- turno 1: Charmander contra Starmie
É super eficaz!
Starmie ataca Charmander e tira 70 de vida.
Charmander tem 20/150 de vida.
-- turno 2: Starmie contra Charmander
Charmander ataca Starmie e tira 40 de vida.
Starmie tem 10/150 de vida.
-- turno 3: Charmander contra Starmie
É super eficaz!
Starmie ataca Charmander e tira 70 de vida.
Charmander está KO (0/150).
-- turno 4: Starmie contra Charmander
Charmander está KO e não pode atacar.
-- turno 5: Charmander contra Starmie
Charmander já está KO.
-- turno 6: Starmie contra Charmander
```

As linhas `-- turno` são do programa que pede os turnos. Os quatro primeiros turnos estão certos, e o Charmander cai no quarto. Depois disso, o gerador continua, porque o `count` não tem fim. Num `for`, o combate nunca acabava.

### Parar no KO

O combate acaba quando o Pokémon atacado fica KO. Num gerador, o `return` acaba a função, e o pedido que lá chega recebe o `StopIteration`. Basta pô-lo a seguir ao `yield`:

```python
            quem.atacar(alvo)
            yield numero, quem, alvo
            if alvo.vida == 0:
                return
```

A verificação fica a seguir ao `yield`, e não antes, para o turno do KO também ser entregue. Com o `return` antes do `yield`, quem pedisse os turnos nunca via o quarto, o que acabou o combate. Assim, o gerador entrega o turno 4 e fica em pausa. No pedido seguinte, continua a seguir ao `yield`, vê o Charmander com vida 0 e acaba.

### O combater consome os turnos

O `combater` troca o `while True` por um `for` que pede os turnos até o gerador acabar:

```python
        # O for pede os turnos ao gerador, um de cada vez, até ele acabar.
        # Cada turno já fez o seu ataque: aqui não há mais nada a fazer.
        for _turno in self.turnos(atacante, defensor):
            pass
        vencedor = desafiante if defensor.vida == 0 else self.lider
```

O corpo do `for` não precisa de fazer nada, porque cada turno já fez o seu ataque, dentro do gerador. O `pass` é a instrução que não faz nada, e serve para o bloco não ficar vazio. O sublinhado no início de `_turno` diz a quem lê que a variável não se usa. Quando o gerador acaba, o Pokémon do líder está KO ou o do desafiante está, e o operador condicional escolhe o vencedor.

O `python3 ginasio.py` mostra a mesma saída da versão 02, linha a linha, e os 22 testes dessa versão continuam a passar. No `test_ginasio.py` da versão 06, há mais três testes: um para o `for` do treinador e dois para os turnos. Este confirma que eles alternam e acabam no KO:

```python
def test_os_turnos_alternam_e_acabam_no_ko(cerulean):
    """Os turnos alternam entre os dois Pokémon, e o último é o do KO."""
    charmander = PokemonFogo("Charmander", 90, 40)
    starmie = cerulean.lider.escolher_pokemon()
    turnos = list(cerulean.turnos(charmander, starmie))
    # O Starmie tira 70 por ataque (água contra fogo): o Charmander cai no turno 4.
    assert [(numero, quem.nome) for numero, quem, _alvo in turnos] == [
        (1, "Charmander"), (2, "Starmie"), (3, "Charmander"), (4, "Starmie")]
    assert charmander.vida == 0
```

O `list` pede todos os turnos ao gerador, e o combate faz-se ali, todo. A comprehension desfaz cada tuplo em três variáveis e fica só com o número e o nome de quem atacou.

### Ver os turnos um a um

Com o gerador, o combate pode andar um turno de cada vez, e parar onde se quiser. Este programa liga o `DEBUG`, pede o primeiro turno com `next` e os dois seguintes com o `islice`:

```python
# turno_a_turno.py: os turnos de um combate, pedidos um a um.
import itertools
import logging

from ginasio import Ginasio, Lider
from pokemon import PokemonAgua, PokemonFogo

logging.basicConfig(level=logging.DEBUG, format="[%(levelname)s] %(name)s: %(message)s")
cerulean = Ginasio("Cerulean", Lider.com_equipa("Misty", [PokemonAgua("Starmie", 90, 35)]))
charmander = PokemonFogo("Charmander", 90, 40)
starmie = cerulean.lider.escolher_pokemon()
turnos = cerulean.turnos(charmander, starmie)
print("Gerador criado: ainda nenhum ataque.")
numero, quem, alvo = next(turnos)
print(f"Turno {numero}: atacou {quem.nome}.")
for numero, quem, alvo in itertools.islice(turnos, 2):
    print(f"Turno {numero}: atacou {quem.nome}.")
print(f"Em pausa: {charmander.nome} com {charmander.vida}, {starmie.nome} com {starmie.vida}.")
```

```text
Gerador criado: ainda nenhum ataque.
[DEBUG] pokemon: Charmander (90) vai atacar Starmie (90).
Charmander ataca Starmie e tira 40 de vida.
Starmie tem 50/150 de vida.
Turno 1: atacou Charmander.
[DEBUG] pokemon: Starmie (50) vai atacar Charmander (90).
É super eficaz!
Starmie ataca Charmander e tira 70 de vida.
Charmander tem 20/150 de vida.
Turno 2: atacou Starmie.
[DEBUG] pokemon: Charmander (20) vai atacar Starmie (50).
Charmander ataca Starmie e tira 40 de vida.
Starmie tem 10/150 de vida.
Turno 3: atacou Charmander.
Em pausa: Charmander com 20, Starmie com 10.
```

Criar o gerador não fez nenhum ataque. Cada turno começa pela linha do decorador, que diz quem vai atacar quem, com as vidas de antes. Depois de três turnos, o combate está em pausa, com o Charmander a 20 e o Starmie a 10. Nenhuma lista de turnos foi construída, e o quarto turno só acontece se alguém o pedir.

```mermaid
sequenceDiagram
    participant P as quem pede
    participant G as gerador turnos
    participant A as atacar decorado
    P->>G: next
    G->>A: quem.atacar(alvo)
    A-->>G: registo e ataque feitos
    G-->>P: (1, Charmander, Starmie), e fica em pausa
    P->>G: next
    G->>A: quem.atacar(alvo)
    A-->>G: registo e ataque feitos
    G-->>P: (2, Starmie, Charmander), e fica em pausa
```

Em cada pedido, o gerador acorda, faz um ataque através do `atacar` decorado, entrega o turno e volta à pausa. Quem pede decide quando o combate avança.

## Erros frequentes

### Chamar um gerador e esperar que ele trabalhe

Uma linha como `cerulean.turnos(charmander, starmie)`, sozinha, não faz nenhum ataque. Chamar um gerador só o cria. O corpo só corre quando alguém pede um valor, com `next`, com um `for` ou com uma função como o `list` ou o `sum`. Se um combate "não acontece", confirma se os turnos estão a ser pedidos.

### `TypeError: 'NoneType' object is not callable`

O decorador não tem o `return atacar_com_registo` no fim. Sem ele, o decorador devolve `None`, e o nome `atacar` passa a guardar `None`. A primeira chamada a um `atacar` rebenta com esta mensagem, que quer dizer "o objeto None não se pode chamar". O `return` do decorador devolve a função de dentro, sem parênteses.

### A função de dentro sem o self

Com `def atacar_com_registo(alvo):`, sem o `self`, a primeira chamada dá `TypeError: atacar_com_registo() takes 1 positional argument but 2 were given`, "recebe 1 argumento, mas foram dados 2". Nas versões recentes do Python, como a 3.14, o nome aparece como `registar_ataque.<locals>.atacar_com_registo()`; no Python 3.9, aparece só `atacar_com_registo()`. A função de dentro fica no lugar do método e recebe o que ele recebia: o objeto e o alvo. Por isso, tem os mesmos parâmetros do `atacar`.

### `NameError: name 'Iterator' is not defined`

A anotação usa o `Iterator`, que não foi importado. No Python 3.9, as anotações leem-se quando a classe é lida, e o erro aparece logo ao importar o `ginasio.py`. No Python 3.14, as anotações só se leem quando alguém as pede. O programa corre sem este erro, e os testes passam todos, mas o ficheiro falha nas versões anteriores. A linha do `typing` passa a ser `from typing import Iterator, Optional`.

O `itertools` sem o seu `import` dá um erro parecido, `NameError: name 'itertools' is not defined`, que no Python 3.14 continua com `Did you forget to import 'itertools'?`, "esqueceste-te de importar o itertools?". Aparece só quando se pede o primeiro turno, porque só aí corre a linha do `count`.

### As linhas de DEBUG não aparecem

O decorador escreve com `logger.debug`, e o nível do `basicConfig` é `INFO`, como na demonstração do `ginasio.py`. As mensagens de `DEBUG` só aparecem com `level=logging.DEBUG`. Confirma também que o `basicConfig` é chamado uma só vez, no início: uma segunda chamada não muda nada.

## Palavras novas deste guia

- Iterável: um objeto que se pode percorrer com `for`, como uma lista; o `iter` pede-lhe um iterador.
- Iterador: o objeto que entrega os valores de um iterável um de cada vez, com `next`, e se lembra de onde vai.
- `StopIteration`: a exceção que o `next` lança quando o iterador já não tem valores; o `for` apanha-a e acaba.
- Protocolo de iteração: o combinado entre o `for` e os objetos; um objeto é iterável quando tem um `__iter__` que devolve um iterador.
- Gerador: uma função com `yield`; chamá-la dá um iterador que corre o corpo aos bocados, um `yield` de cada vez.
- `yield`: entrega um valor a quem pediu e deixa o gerador em pausa nessa linha, até ao pedido seguinte.
- Avaliação preguiçosa: calcular cada valor só quando alguém o pede.
- Expressão geradora: uma comprehension entre parênteses curvos, que dá um gerador em vez de uma lista.
- `itertools`: o módulo da biblioteca padrão com iteradores já feitos, como o `count`, que conta sem fim, e o `islice`, que corta os primeiros valores.
- Função de dentro: uma função definida dentro de outra; num decorador, é a que fica com o nome da função decorada.
- Gestor de contexto: o objeto que o `with` usa para preparar à entrada do bloco e arrumar à saída, também quando há uma exceção.
- Introspeção: um programa examinar os seus próprios objetos enquanto corre, com o `type`, o `isinstance`, o `hasattr` ou o `getattr`.
- Metaclasse: uma classe cujos objetos são classes; o `type` é a metaclasse das classes normais.
- Código que gera código: um programa que escreve código enquanto corre, como o `@dataclass` faz com o `__init__`.
- Corrotina: uma função com `async def`, que fica em pausa nos `await` à espera de alguma coisa.
- Concorrência: várias tarefas a avançar no mesmo intervalo de tempo, alternando nos pontos de espera.
- Tuplo: um grupo de valores entre parênteses, separados por vírgulas, que se desfaz com `a, b = tuplo`.

## O que vem a seguir

No [tema seguinte](07-pacotes-e-serializacao.md), organizas o ginásio num pacote, guardas a equipa num ficheiro JSON e dás-lhe duas interfaces, um menu no terminal e uma janela.

## Para saber mais

- [Iterators](https://docs.python.org/3/tutorial/classes.html#iterators): o `iter`, o `next` e o `__iter__`, no tutorial oficial do Python, em inglês. As duas secções seguintes falam dos geradores e das expressões geradoras.
- [itertools](https://docs.python.org/3/library/itertools.html): todos os iteradores do módulo, com exemplos, em inglês.
- [contextlib](https://docs.python.org/3/library/contextlib.html): o `@contextmanager` e outros gestores de contexto já feitos, em inglês.
- [Coroutines and Tasks](https://docs.python.org/3/library/asyncio-task.html): as corrotinas, o `await` e o `asyncio.gather`, em inglês.

![Rodapé](../../imagens/rodape.png)
