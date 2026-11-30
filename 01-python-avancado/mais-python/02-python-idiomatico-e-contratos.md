![Cabeçalho](../../imagens/cabecalho.png)

# Python idiomático e contratos simples

Neste guia, reescreves partes do ginásio Pokémon com as formas que o Python tem para dizer o mesmo em menos linhas. São as list comprehensions, o operador condicional, o valor de verdade e a lambda. Os testes do tema 05 confirmam, a cada mudança, que o ginásio continua a fazer o mesmo. Escreves também anotações de tipo nos métodos, que dizem o que cada um recebe e devolve.

Usa, do guia 05, os testes e o que os torna úteis, e, do guia 03, as anotações dos campos de uma dataclass e as funções entregues a outras funções. Rever: [Correr os testes com o pytest](../05-testes-com-pytest.md#correr-os-testes-com-o-pytest) e [Um teste tem de distinguir o certo do errado](../05-testes-com-pytest.md#um-teste-tem-de-distinguir-o-certo-do-errado). Do guia 03: [As anotações de tipo dizem que linhas são campos](../03-objetos-e-composicao.md#as-anotações-de-tipo-dizem-que-linhas-são-campos) e [Entregar uma função a outra função](../03-objetos-e-composicao.md#entregar-uma-função-a-outra-função). Para praticar: [laboratório](02-python-idiomatico-e-contratos-laboratorio.md) e [ficha de exercícios](02-python-idiomatico-e-contratos-exercicios.md).

## Neste guia

1. [Parte 1: Reescrever sem mudar o comportamento](#parte-1-reescrever-sem-mudar-o-comportamento)
2. [Parte 2: Comparar e procurar](#parte-2-comparar-e-procurar)
3. [Parte 3: Funções numa linha e casos vazios](#parte-3-funções-numa-linha-e-casos-vazios)
4. [Parte 4: Contratos simples](#parte-4-contratos-simples)
5. [Parte 5: Estilo e âmbito](#parte-5-estilo-e-âmbito)
6. [Exemplo guiado: a escolha do líder, do ciclo ao max](#exemplo-guiado-a-escolha-do-líder-do-ciclo-ao-max)

## Parte 1: Reescrever sem mudar o comportamento

### Os testes são a rede de uma reescrita

O ginásio do tema 05 funciona, e tem 22 testes que o confirmam. Algumas partes dele, porém, dão mais trabalho a ler do que deviam. O `escolher_pokemon` do `Lider` é uma delas:

```python
class Lider(Treinador):
    """Um Lider É UM Treinador que escolhe sempre o Pokémon com mais vida."""

    def escolher_pokemon(self):
        """Devolve o Pokémon da equipa com mais vida, ou None se estão todos KO."""
        escolhido = None
        for pokemon in self.equipa:
            if pokemon.vida > 0:
                if escolhido is None or pokemon.vida > escolhido.vida:
                    escolhido = pokemon
        return escolhido
```

Para perceberes o que o método devolve, tens de seguir o ciclo de cabeça. O `escolhido` começa em `None`, e cada Pokémon com vida que tenha mais vida do que ele toma o seu lugar. O que o método faz cabe numa frase: o Pokémon com mais vida, se houver algum com vida. O Python tem formas de escrever o código mais perto dessa frase.

Escrever **Python idiomático** é usar as formas que a linguagem tem para cada tarefa, como fazem os programadores que a usam todos os dias. A palavra vem de idioma. Numa língua, há maneiras de dizer as coisas que soam naturais a quem a fala.

Código idiomático não quer dizer o código mais curto. Quer dizer o código que se lê depressa, por quem conhece a linguagem. E uma reescrita só serve se o programa continuar a fazer exatamente o mesmo, nos casos normais e nos de fronteira.

Por isso, uma reescrita segue sempre a mesma regra. Antes de mudares, os testes passam. Mudas uma coisa de cada vez. Depois de cada mudança, corres outra vez todos os testes. Se um falha, a mudança mudou o comportamento, e desfazes ou corriges antes de continuares.

```mermaid
flowchart LR
    inicio["os testes passam"] --> mudar["mudar uma coisa"]
    mudar --> correr["correr todos os testes"]
    correr -- "passam" --> mudar
    correr -- "um falha" --> desfazer["desfazer ou corrigir"]
    desfazer --> correr
```

O ciclo começa com os testes a passar. Depois de cada mudança, correm-se todos os testes. Se passam, segue-se para a mudança seguinte. Se um falha, desfaz-se ou corrige-se antes de avançar.

Os testes fazem de rede, como a rede por baixo de um trapezista. Não impedem o erro, mas apanham-no logo. Um teste que falha depois de uma reescrita é um teste de regressão a fazer o seu trabalho.

Os exemplos deste guia correm numa pasta tua, fora da pasta do repositório dos alunos, com os seis ficheiros da pasta [02-python-idiomatico-e-contratos](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/) dos exemplos. É a versão do ginásio já reescrita, com os mesmos 22 testes do tema 05. Na pasta, `python3 -m pytest` corre-os todos:

```text
collected 22 items

test_ginasio.py .......                                                  [ 31%]
test_pokemon.py ...............                                          [100%]

============================== 22 passed in 0.02s ==============================
```

Os 22 passam, como na pasta 05. O código mudou, e o comportamento não.

As saídas deste guia são as do Python 3.14. Noutras versões, os tracebacks e algumas mensagens de erro podem ter um aspeto um pouco diferente.

### Uma list comprehension constrói uma lista

O `escolher_pokemon` do `Treinador` e o do `Lider` começam pela mesma pergunta: que Pokémon da equipa ainda têm vida? Um método que devolva essa lista serve aos dois. Com um ciclo, fica assim:

```python
    def pokemons_com_vida(self):
        """Devolve uma lista nova com os Pokémon da equipa que ainda podem lutar."""
        com_vida = []
        for pokemon in self.equipa:
            if pokemon.vida > 0:
                com_vida.append(pokemon)
        return com_vida
```

São quatro linhas e uma variável só para dizer "os Pokémon da equipa que têm vida". Quem lê tem de seguir o ciclo para descobrir que o resultado é uma lista filtrada.

Uma **list comprehension**, em português compreensão de lista, é uma expressão entre parênteses retos que constrói uma lista nova a partir de outra, numa só linha. O método do ginásio fica assim:

```python
    def pokemons_com_vida(self):
        """Devolve uma lista nova com os Pokémon da equipa que ainda podem lutar."""
        # A list comprehension faz numa linha o que o ciclo com append fazia:
        # um Pokémon por cada um da equipa, só se tiver vida.
        return [pokemon for pokemon in self.equipa if pokemon.vida > 0]
```

A forma é `[expressão for variável in lista if condição]`, e lê-se quase como uma frase: "o `pokemon`, por cada `pokemon` da equipa, se tiver vida". Cada parte corresponde a uma linha do ciclo:

| Na list comprehension | No ciclo |
| --- | --- |
| `pokemon`, no início: o que entra na lista nova | `com_vida.append(pokemon)` |
| `for pokemon in self.equipa` | `for pokemon in self.equipa:` |
| `if pokemon.vida > 0`, no fim | `if pokemon.vida > 0:` |

A parte do `if` é opcional. Sem ela, entram todos os elementos. A expressão do início também pode transformar cada elemento, em vez de o copiar. Este programa usa as duas formas:

```python
# com_vida.py: os Pokémon do Ash que ainda podem lutar, e os nomes deles.
from ginasio import Treinador
from pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 0, 40), PokemonPlanta("Bulbasaur", 110, 25, 20), PokemonAgua("Squirtle", 100, 30)])
com_vida = ash.pokemons_com_vida()
print(len(com_vida))
nomes = [pokemon.nome for pokemon in com_vida]
print(nomes)
print(len(ash.equipa))
```

```text
2
['Bulbasaur', 'Squirtle']
3
```

A list comprehension do `pokemons_com_vida` percorre a equipa uma vez, e a tabela mostra cada passo:

| Passo | `pokemon` | `pokemon.vida > 0` | A lista nova |
| --- | --- | --- | --- |
| 1 | Charmander, com 0 de vida | `False` | `[]` |
| 2 | Bulbasaur, com 110 | `True` | `[Bulbasaur]` |
| 3 | Squirtle, com 100 | `True` | `[Bulbasaur, Squirtle]` |

O Charmander está KO e fica de fora, por isso a lista tem dois Pokémon. A segunda list comprehension não tem `if`, e transforma cada Pokémon no seu nome, e a lista dos nomes tem os mesmos dois. A última linha mostra que a equipa continua com três: a list comprehension constrói uma lista nova e não mexe na original.

Uma list comprehension serve para construir uma lista, e só isso. O ciclo do `com_equipa`, que chama o `capturar` para cada Pokémon, não constrói lista nenhuma, e por isso fica um ciclo. Uma list comprehension só para chamar um método, como `[print(pokemon.nome) for pokemon in equipa]`, funciona, mas constrói uma lista de `None` que ninguém usa.

<details>
<summary>Para ires mais longe: dicionários e conjuntos numa linha</summary>

Com chavetas, a mesma forma constrói um dicionário ou um conjunto. Com `nome: valor` no início, é um dicionário:

```python
vidas = {pokemon.nome: pokemon.vida for pokemon in equipa}
```

Com a equipa do Ash do `com_vida.py` em `equipa`, o `vidas` fica `{'Charmander': 0, 'Bulbasaur': 110, 'Squirtle': 100}`. Só com um valor no início, como `{pokemon.tipo for pokemon in equipa}`, é um conjunto, que guarda cada valor uma só vez.

</details>

### O operador condicional escolhe um de dois valores

Com o `pokemons_com_vida`, o `escolher_pokemon` do `Treinador` só tem de decidir uma coisa. Se a lista tem algum Pokémon, devolve o primeiro; se está vazia, devolve `None`. Com um `if`, são duas linhas de `return` para uma escolha entre dois valores:

```python
        com_vida = self.pokemons_com_vida()
        if len(com_vida) > 0:
            return com_vida[0]
        return None
```

O **operador condicional** escolhe um de dois valores numa só expressão: `valor_se_verdade if condição else valor_se_falso`. O Python avalia primeiro a condição. Se é verdadeira, o resultado é o valor da esquerda; se é falsa, o da direita.

A decisão do `Treinador` fica numa linha, que se lê como uma frase: "o primeiro com vida, se houver algum, senão `None`".

```python
        com_vida = self.pokemons_com_vida()
        return com_vida[0] if len(com_vida) > 0 else None
```

O `else` é obrigatório, porque a expressão tem sempre de dar um valor. E só o valor escolhido é calculado. Com a lista vazia, o `com_vida[0]` nunca corre.

```python
# condicional.py: o operador condicional escolhe um de dois valores.
from ginasio import Treinador
from pokemon import PokemonFogo

for vida in [40, 0]:
    charmander = PokemonFogo("Charmander", vida, 40)
    estado = "KO" if charmander.vida == 0 else "pronto"
    print(charmander.nome, estado)
brock = Treinador("Brock")
com_vida = brock.pokemons_com_vida()
escolhido = com_vida[0] if len(com_vida) > 0 else None
print(escolhido)
```

O Brock acabou de ser criado e não tem Pokémon. O que escreve a última linha, e porque não dá `IndexError`?

```text
Charmander pronto
Charmander KO
None
```

A lista do Brock está vazia, a condição é falsa, e o resultado é o valor da direita, `None`. O `com_vida[0]`, que daria `IndexError` numa lista vazia, nunca chega a ser calculado.

Sem o `else`, o Python recusa a linha antes de correr o programa, com um `SyntaxError`.

O operador condicional serve para escolher um valor. Para fazer uma ação, como escrever no ecrã ou lançar uma exceção, ou quando há mais do que dois casos, o `if` com `elif` continua a ser mais claro.

### O valor de verdade: o que conta como falso

A condição `len(com_vida) > 0` pergunta se a lista tem alguma coisa, mas pergunta-o pelo caminho mais comprido. Conta os elementos e compara a contagem com zero. O Python deixa pôr no `if` qualquer valor, e não só `True` ou `False`.

O **valor de verdade** de um valor é o que ele conta num `if`, verdadeiro ou falso. A função `bool` mostra-o.

Contam como falsos: o `False`, o `None`, o zero (`0` e `0.0`), o texto vazio `""`, a lista vazia `[]` e o dicionário vazio `{}`. Todos os outros valores contam como verdadeiros.

```python
# verdade.py: o valor de verdade de alguns valores.
print(bool(0), bool(150), bool(-5))
print(bool(""), bool("Ash"), bool(" "))
print(bool([]), bool([0]), bool(None))
```

```text
False True True
False True True
False True False
```

Três destes resultados enganam à primeira vista. O `-5` conta como verdadeiro, porque só o zero é falso. O `" "`, com um espaço, não é um texto vazio. E o `[0]` é uma lista com um elemento: conta o tamanho da lista, e não o que está lá dentro.

Com o valor de verdade, a condição do `Treinador` fica `if com_vida`, que se lê "se há Pokémon com vida". É a forma da pasta 02:

```python
    def escolher_pokemon(self):
        """Devolve o primeiro Pokémon da equipa que ainda pode lutar, ou None."""
        com_vida = self.pokemons_com_vida()
        # Uma lista vazia conta como falso: sem Pokémon com vida, devolve None.
        return com_vida[0] if com_vida else None
```

O valor de verdade serve bem a pergunta "tem alguma coisa?", com listas e com textos. Não serve quando o zero é um valor válido, nem quando os números negativos contam. Por isso, a list comprehension continua com `if pokemon.vida > 0`. Esta condição diz a regra do jogo, "tem vida", e não depende de o set nunca deixar a vida negativa. O `is None` também fica. O `combater` do ginásio pergunta `atacante is None`, que diz exatamente o que se quer saber.

### Mais curto não quer dizer igual

Um colega olha para o `escolher_pokemon` do `Treinador` e propõe uma versão ainda mais curta, sem o `pokemons_com_vida`:

```python
    def escolher_pokemon(self):
        """Devolve o primeiro Pokémon da equipa que ainda pode lutar, ou None."""
        return self.equipa[0] if self.equipa else None
```

Usa o operador condicional e o valor de verdade, e cabe numa linha. Com esta versão, `python3 -m pytest` diz `22 passed`. A demonstração do ginásio, com `python3 ginasio.py`, conta outra história. O segundo combate fica assim:

```text
=== Ash desafia Misty no ginásio de Cerulean ===
Charmander está KO e não pode atacar.
Charmander já está KO.
```

E o histórico, no fim, tem três combates perdidos pelo Charmander:

```text
Histórico do ginásio de Cerulean:
 - Ash com Charmander: venceu Misty
 - Ash com Charmander: venceu Misty
 - Ash com Charmander: venceu Misty
```

A versão do colega devolve o primeiro Pokémon da equipa, mesmo que esteja KO. Depois do primeiro combate, o Charmander do Ash está KO, e é escolhido outra vez. O Ash nunca chega a usar o Bulbasaur.

| Equipa do treinador | A versão da pasta 02 | A versão do colega |
| --- | --- | --- |
| Vazia | `None` | `None` |
| Charmander com vida | Charmander | Charmander |
| Charmander KO e Bulbasaur com vida | Bulbasaur | Charmander, que está KO |

Os 22 testes passaram porque nenhum deles tem um treinador com o primeiro Pokémon KO. Os testes só protegem o que testam. Este caso era um buraco na rede, e foi a demonstração que deu por ele.

Antes de aceitares uma versão mais curta, compara-a com a anterior caso a caso, sobretudo nos de fronteira: a equipa vazia, o primeiro KO, todos KO. Se encontrares um caso que nenhum teste cobre, escreve o teste que o cobre, antes de mudares o código.

## Parte 2: Comparar e procurar

### Comparações encadeadas

A vida de um Pokémon vai de `VIDA_MINIMA` a `VIDA_MAXIMA`, de 0 a 150. Para saber se um valor está dentro dos limites, a forma que já conheces repete o nome do valor: `VIDA_MINIMA <= vida and vida <= VIDA_MAXIMA`.

Uma **comparação encadeada** junta duas comparações sem o `and`, como na matemática: `VIDA_MINIMA <= vida <= VIDA_MAXIMA`. O Python lê-a como as duas comparações ligadas por `and`, e só dá `True` se as duas forem verdadeiras.

```python
# limites.py: uma comparação encadeada diz se a vida está dentro dos limites.
from pokemon import VIDA_MAXIMA, VIDA_MINIMA

for vida in [-1, 0, 90, 150, 151]:
    print(vida, VIDA_MINIMA <= vida <= VIDA_MAXIMA)
```

```text
-1 False
0 True
90 True
150 True
151 False
```

Os dois limites, 0 e 150, ficam dentro, porque a comparação usa `<=`. O -1 e o 151, os primeiros valores de fora, dão `False`.

Qualquer comparação se pode encadear: `<`, `<=`, `>`, `>=`, `==` e `!=`. A forma que se lê bem é a do intervalo, com o valor no meio e os dois sinais virados para o mesmo lado. Uma cadeia como `a < b > c` é válida, mas obriga quem lê a desfazê-la de cabeça.

O set da vida do `pokemon.py` não usa uma comparação encadeada, e faz bem. Não pergunta só se o valor está dentro. Corrige-o para um limite ou para o outro, e cada limite tem a sua ação. A comparação encadeada serve quando a resposta é um sim ou um não sobre um intervalo.

<details>
<summary>Para ires mais longe: a mesma linha em C</summary>

No C do 10.º ano, `0 <= vida <= 150` também compila, mas não faz o que parece. O C calcula primeiro `0 <= vida`, que dá 0 ou 1, e depois compara esse 0 ou 1 com 150. O resultado é sempre verdadeiro, mesmo com a vida a 200. Em C, escreve-se `0 <= vida && vida <= 150`. Cada linguagem tem as suas regras: a mesma linha pode estar certa numa e errada noutra.

</details>

### O operador in procura numa coleção

O `combater` do ginásio só junta o desafiante à lista dos desafiantes se ele ainda lá não estiver:

```python
        if desafiante not in self.desafiantes:
            self.desafiantes.append(desafiante)
```

Sem o `in`, era preciso um ciclo com uma variável que começa em `False` e passa a `True` quando encontra o desafiante. O `in` faz essa procura sozinho. A expressão `valor in coleção` dá `True` se o valor está na coleção, e `False` se não está. O `not in` dá o contrário.

O `in` funciona com listas, com textos e com dicionários. Num texto, procura um pedaço: `"KO" in "Charmander está KO (0/150)."` dá `True`. Num dicionário, procura nas chaves, e não nos valores. Com `vantagens = {"Fogo": "Planta", "Água": "Fogo", "Planta": "Água"}`, o `"Fogo" in vantagens` dá `True`, e para procurar nos valores escreve-se `"Planta" in vantagens.values()`.

Numa lista, o `in` compara cada elemento com o valor pedido usando o `==`. O que conta como igual depende da classe, como viste no [guia 03](../03-objetos-e-composicao.md#o-que-o-print-e-o--fazem-com-um-objeto):

```python
# procura.py: o in compara com o ==, e o == depende da classe.
from ginasio import Combate, Ginasio, Lider, Treinador
from pokemon import PokemonAgua, PokemonPlanta

misty = Lider.com_equipa("Misty", [PokemonAgua("Starmie", 90, 35)])
cerulean = Ginasio("Cerulean", misty)
ash = Treinador.com_equipa("Ash", [PokemonPlanta("Bulbasaur", 110, 25, 20)])
cerulean.combater(ash)
print(ash in cerulean.desafiantes)
print(Treinador("Ash") in cerulean.desafiantes)
print(Combate("Ash", "Bulbasaur", "Ash") in cerulean.combates)
```

Depois das linhas do combate, que o Bulbasaur ganha, o programa escreve:

```text
True
False
True
```

O primeiro `in` encontra o próprio objeto `ash`. O segundo procura um treinador novo, com o mesmo nome, e não o encontra. Num objeto de uma classe normal, o `==` só é verdadeiro para o mesmo objeto. O terceiro procura um `Combate` novo e encontra-o, porque o `==` de uma dataclass compara os campos, e os três são iguais.

## Parte 3: Funções numa linha e casos vazios

### Uma lambda é uma função numa só expressão

Na equipa do Ash, qual é o Pokémon com mais ataque? Com uma lista de números, o `max` do 10.º ano resolvia: `max([30, 40, 25])` dá `40`. Com a lista dos Pokémon, não resolve:

```python
# sem_chave.py: o max sem chave não sabe comparar Pokémon.
from pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

equipa = [PokemonAgua("Squirtle", 95, 30), PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)]
print(max(equipa).nome)
```

```text
Traceback (most recent call last):
  File ".../sem_chave.py", line 5, in <module>
    print(max(equipa).nome)
          ~~~^^^^^^^^
TypeError: '>' not supported between instances of 'PokemonFogo' and 'PokemonAgua'
```

A mensagem quer dizer que o `>` não sabe comparar um `PokemonFogo` com um `PokemonAgua`. O `max` compara os elementos com `>`, e ninguém disse ao Python que um Pokémon é maior do que outro. Pode ser pela vida, pelo ataque ou pelo nome.

O `max` aceita um argumento com nome, a **chave**, em inglês `key`. A chave é uma função que recebe um elemento e devolve o valor pelo qual ele se compara. O `max` chama a chave com cada elemento e devolve o elemento que deu o maior valor. A chave pode ser uma função escrita com `def`, entregue sem parênteses, como no guia 03:

```python
def ataque_de(pokemon):
    """Devolve o ataque do Pokémon, que é o valor que o max compara."""
    return pokemon.ataque


print(max(equipa, key=ataque_de).nome)
```

São quatro linhas e um nome novo para uma função que só se usa ali, e que só devolve `pokemon.ataque`.

Uma **lambda** é uma função sem nome, escrita numa só expressão: `lambda pokemon: pokemon.ataque`. Antes dos dois pontos estão os parâmetros, e depois deles a expressão, cujo valor é o que a função devolve. Não leva `return` nem docstring.

```python
# maior_ataque.py: o max com uma chave, primeiro com um def e depois com uma lambda.
from pokemon import PokemonAgua, PokemonFogo, PokemonPlanta


def ataque_de(pokemon):
    """Devolve o ataque do Pokémon, que é o valor que o max compara."""
    return pokemon.ataque


equipa = [PokemonAgua("Squirtle", 95, 30), PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)]
print(max([30, 40, 25]))
print(max(equipa, key=ataque_de).nome)
print(max(equipa, key=lambda pokemon: pokemon.ataque).nome)
print(max(equipa, key=lambda pokemon: pokemon.vida).nome)
```

```text
40
Charmander
Charmander
Bulbasaur
```

A segunda e a terceira linhas dão o mesmo: a lambda faz o que o `ataque_de` fazia. A tabela mostra o que o `max` faz com a chave do ataque:

| Elemento | O que a chave devolve | O maior até aqui |
| --- | --- | --- |
| Squirtle | 30 | Squirtle, com 30 |
| Charmander | 40 | Charmander, com 40 |
| Bulbasaur | 25 | Charmander, com 40 |

O `max` devolve o Pokémon, e não o 40: a chave só serve para comparar. Na última linha, com outra lambda, o mesmo `max` escolhe pela vida, e o Bulbasaur, com 110, é o maior. Se dois elementos empatarem no maior valor, o `max` devolve o primeiro deles.

A lambda serve para uma expressão curta usada num só sítio, como a chave de um `max`. Uma regra com mais de uma expressão, ou usada em vários sítios, escreve-se com `def`, com um nome e uma docstring.

<details>
<summary>Para ires mais longe: o min e o sorted também têm chave</summary>

O `min` e o `sorted` aceitam a mesma chave. Com a equipa deste exemplo, `min(equipa, key=lambda pokemon: pokemon.vida)` dá o Charmander, que tem 90 de vida. O `sorted(equipa, key=lambda pokemon: pokemon.vida)` devolve uma lista nova, do Pokémon com menos vida para o que tem mais: Charmander, Squirtle e Bulbasaur.

</details>

### Os casos vazios precisam de guarda

O `max` precisa de pelo menos um elemento. Com uma lista vazia, não há maior, e o `max` lança uma exceção:

```python
# vazios.py: algumas operações com uma lista vazia.
vidas = []
print(len(vidas), sum(vidas), [vida * 2 for vida in vidas], 90 in vidas)
print(max(vidas) if vidas else None)
print(max(vidas))
```

```text
0 0 [] False
None
Traceback (most recent call last):
  File ".../vazios.py", line 5, in <module>
    print(max(vidas))
          ~~~^^^^^^^
ValueError: max() iterable argument is empty
```

A mensagem quer dizer que o `max` recebeu uma coleção vazia.

Um **caso vazio** é o caso em que a coleção não tem nenhum elemento: a equipa vazia, a lista dos Pokémon com vida quando estão todos KO, um texto vazio. Algumas operações lidam bem com ele, e outras rebentam:

| Com a lista vazia | O que acontece |
| --- | --- |
| `len(lista)` | Dá 0 |
| `sum(lista)` | Dá 0 |
| Um `for`, ou uma list comprehension | O `for` não corre nenhuma vez; a list comprehension dá `[]` |
| `valor in lista` | Dá `False` |
| `max(lista)` e `min(lista)` | `ValueError` |
| `lista[0]` | `IndexError` |
| `sum(lista) / len(lista)` | `ZeroDivisionError`, a divisão por zero |

No exemplo guiado do guia 05, uma das versões erradas do `escolher_pokemon` rebentava com o `self.equipa[0]` na equipa vazia. É a linha do `IndexError` desta tabela.

Uma **guarda** é uma condição que vem antes de uma operação que falha com o caso vazio, e que decide o que dar nesse caso. Na segunda linha do `vazios.py`, a guarda é o `if vidas`. Com a lista vazia, o operador condicional dá `None` sem chegar a chamar o `max`.

Antes de escreveres uma operação sobre uma lista, pergunta: e se a lista estiver vazia? O que o método deve devolver nesse caso não se tira do código. Tira-se do contrato, o que a docstring promete, como o `None` do `escolher_pokemon`.

## Parte 4: Contratos simples

### As anotações de tipo dizem o que entra e o que sai

Ao ler `def calcular_dano(self, alvo):`, quem usa o método não sabe o que é o `alvo`. Pode ser um Pokémon, o nome de um Pokémon ou um tipo. A docstring diz que o método devolve a vida que tira, mas não diz se é um número inteiro.

No guia 03, cada campo da dataclass `Combate` tinha uma anotação de tipo, como `desafiante: str`. Os parâmetros de um método também se anotam. A seguir ao nome do parâmetro, escrevem-se dois pontos e o tipo. O tipo do valor devolvido escreve-se depois dos parênteses, com uma seta, `->`, antes dos dois pontos do `def`. A essa parte chama-se **anotação de retorno**.

Numa linha anotada, cada parte tem o seu lugar. Na linha do `calcular_dano`, são estas:

| Parte de `def calcular_dano(self, alvo: "Pokemon") -> int:` | O que é |
| --- | --- |
| `calcular_dano` | O nome do método |
| `self` | O próprio objeto, que não se anota |
| `alvo` | O parâmetro |
| `: "Pokemon"`, a seguir ao parâmetro | O tipo do parâmetro, que aqui é um Pokémon |
| `-> int`, depois dos parênteses | A anotação de retorno: o método devolve um número inteiro |

Na pasta 02, as linhas dos `def` da classe `Pokemon` estão assim:

- `def __init__(self, nome: str, tipo: str, vida: int, ataque: int) -> None:`
- `def vida(self) -> int:`
- `def vida(self, valor: int) -> None:`
- `def ataque(self) -> int:`
- `def ataque(self, valor: int) -> None:`
- `def verificar_vida(self) -> bool:`
- `def calcular_dano(self, alvo: "Pokemon") -> int:`
- `def atacar(self, alvo: "Pokemon") -> None:`

Lê-se cada linha como uma promessa. O construtor recebe dois textos e dois números inteiros. O get da `vida` devolve um inteiro. O `verificar_vida` devolve `True` ou `False`. O `calcular_dano` recebe outro Pokémon e devolve um inteiro. O `atacar` também recebe um Pokémon, e `-> None` diz que não devolve nada. Faz o ataque e muda a vida do alvo, mas não devolve nenhum valor.

O `"Pokemon"` vai entre aspas porque estas linhas estão dentro da própria classe `Pokemon`. Enquanto o Python lê o corpo da classe, o nome `Pokemon` ainda não existe. Nas versões anteriores ao Python 3.14, sem as aspas, o programa para com `NameError: name 'Pokemon' is not defined`; com elas, corre em todas. Nas classes-filhas, que vêm depois, a classe-mãe já existe, e a anotação é `alvo: Pokemon`, sem aspas.

As anotações e a docstring formam juntas o contrato do método, como o do `anunciar` no guia 03: o que ele recebe, o que devolve e o que promete. A docstring diz o que o método faz; a anotação diz, de forma curta e sempre igual, os tipos.

Com as anotações, `python3 pokemon.py` escreve exatamente o mesmo que antes, e os 22 testes continuam a passar. Uma anotação não muda nada quando o programa corre.

### Uma anotação não é uma validação

A anotação do construtor diz `vida: int`. O que acontece quando alguém passa um texto?

```python
# anotacao.py: a anotação pede um número, e o programa passa um texto.
from pokemon import PokemonFogo

charmander = PokemonFogo("Charmander", "noventa", 40)
print(charmander.vida)
```

```text
Traceback (most recent call last):
  File ".../anotacao.py", line 4, in <module>
    charmander = PokemonFogo("Charmander", "noventa", 40)
  File ".../pokemon.py", line 103, in __init__
    super().__init__(nome, "Fogo", vida, ataque)
    ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File ".../pokemon.py", line 34, in __init__
    self.vida = vida
    ^^^^^^^^^
  File ".../pokemon.py", line 45, in vida
    if valor < VIDA_MINIMA:
       ^^^^^^^^^^^^^^^^^^^
TypeError: '<' not supported between instances of 'str' and 'int'
```

O programa parou, mas não foi a anotação que o parou. O traceback lê-se de baixo para cima. O erro nasceu na linha 45 do `pokemon.py`, no set da vida, quando o `if valor < VIDA_MINIMA` tentou comparar o texto `"noventa"` com o número 0. A mensagem diz que o `<` não sabe comparar um `str` com um `int`. A anotação deixou o texto passar, e o erro só apareceu por acaso, numa comparação mais à frente.

Outros valores errados nem esse acaso têm:

```python
# estranhos.py: valores que as anotações não pedem, e que o Python aceita.
from pokemon import PokemonFogo

charmander = PokemonFogo("Charmander", 90.5, 40)
charmander.verificar_vida()
numero = PokemonFogo(25, 90, 40)
print(numero.nome + 1)
```

```text
Charmander tem 90.5/150 de vida.
26
```

A vida de 90,5 não é um inteiro, e o Charmander ficou com ela. O 25 não é um texto, e passou a ser o nome de um Pokémon, tão número que se lhe soma 1. Nenhuma linha deu erro.

Uma **validação em execução** é código que confirma, quando o programa corre, que um valor cumpre uma regra, e que o recusa ou corrige quando não cumpre. O set da vida é uma validação: corrige os valores fora de 0 a 150. O `raise EquipaCheia` do `capturar` também é: recusa a sétima captura. Uma anotação não é nenhuma destas coisas. É uma informação para quem lê, que o Python guarda e não confirma.

Por isso, a anotação não substitui a validação. Uma regra que o programa tem de cumprir, como a vida entre 0 e 150, precisa de código que a faça cumprir. A anotação diz o que se espera, e a validação garante o que é obrigatório.

<details>
<summary>Para ires mais longe: programas que leem as anotações</summary>

Há programas que leem as anotações sem correr o código e avisam quando uma chamada não as cumpre, como o mypy. Leriam `PokemonFogo("Charmander", "noventa", 40)` e diriam que o segundo argumento devia ser um `int`, antes de o programa correr. Não fazem parte do Python: instalam-se à parte, como o pytest, e este tema não os usa.

</details>

### Anotações com listas e com None

O `escolher_pokemon` devolve um Pokémon, ou `None` quando não há nenhum com vida. Uma anotação `-> Pokemon` mentia, porque às vezes o método devolve `None`. E a equipa de um treinador é uma lista, mas `list` sozinho não diz de quê.

Para uma lista, escreve-se o tipo dos elementos entre parênteses retos: `list[Pokemon]` é uma lista de Pokémon. Para um valor que pode faltar, usa-se o `Optional`: `Optional[Pokemon]` é um Pokémon ou `None`. O `Optional` vem do módulo `typing`, da biblioteca do Python, e importa-se no início do ficheiro, com `from typing import Optional`.

Na pasta 02, o `ginasio.py` importa o `Optional` e a classe `Pokemon`, que antes não precisava de importar. O construtor do `Treinador` fica assim:

```python
    def __init__(self, nome: str) -> None:
        """Cria um treinador com um nome e a equipa vazia."""
        self.nome = nome
        # AGREGAÇÃO: a equipa começa vazia e recebe Pokémon que já existiam.
        self.equipa: list[Pokemon] = []
```

A última linha anota um atributo, dentro do construtor, como os campos da dataclass. Diz que a equipa começa vazia e vai guardar Pokémon. Nos outros quatro métodos do `Treinador`, as linhas dos `def` ficam assim:

- `def com_equipa(cls, nome: str, pokemons: list[Pokemon]) -> "Treinador":`
- `def capturar(self, pokemon: Pokemon) -> None:`
- `def pokemons_com_vida(self) -> list[Pokemon]:`
- `def escolher_pokemon(self) -> Optional[Pokemon]:`

O `com_equipa` devolve `"Treinador"`, entre aspas pela mesma razão do `"Pokemon"`: está dentro do corpo da classe `Treinador`. O `cls` não se anota, como o `self`.

No `Ginasio`, as duas listas são anotadas da mesma forma, com `list[Treinador]` e `list[Combate]`. O `anunciar_combates` ficou com uma anotação só no retorno: `def anunciar_combates(self, anunciador) -> None:`.

O `anunciador` não tem anotação porque não há uma classe para lá escrever. Pelo duck typing do guia 03, serve qualquer objeto com um método `anunciar(combate)`, e é a docstring que o diz. Uma anotação que não acrescenta nada à docstring, ou que obrigava a inventar uma classe, fica de fora.

<details>
<summary>Para ires mais longe: Pokemon | None</summary>

A partir do Python 3.10, um Pokémon ou `None` também se escreve `Pokemon | None`, sem importar nada, e o `|` lê-se "ou". O ginásio usa o `Optional` para correr também no Python 3.9.

</details>

## Parte 5: Estilo e âmbito

### As f-strings formatam números e colunas

Já usas f-strings desde o tema 03, nas mensagens do ginásio. Há duas coisas que ainda não lhes pediste. A vida média de uma equipa sai com casas decimais a mais, como 98.33333333333333. E uma lista de Pokémon escrita linha a linha fica com as colunas desalinhadas.

Dentro das chavetas de uma f-string, depois do valor, podem vir dois pontos e uma **especificação de formato**, um código curto que diz como o valor se escreve. O `:.1f` escreve um número com uma casa decimal, arredondado. O `:<12` escreve o valor encostado à esquerda, num espaço de 12 caracteres, e o `:>4` encostado à direita, num espaço de 4.

```python
# colunas.py: as f-strings alinham colunas e arredondam números.
from pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

equipa = [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20), PokemonAgua("Squirtle", 95, 30)]
for pokemon in equipa:
    print(f"{pokemon.nome:<12}{pokemon.tipo:<8}{pokemon.vida:>4}")
media = sum([pokemon.vida for pokemon in equipa]) / len(equipa)
print(media)
print(f"Vida média: {media:.1f}")
```

```text
Charmander  Fogo      90
Bulbasaur   Planta   110
Squirtle    Água      95
98.33333333333333
Vida média: 98.3
```

Os nomes ocupam sempre 12 caracteres, e os tipos 8, por isso a coluna da vida começa sempre no mesmo sítio. Os números ficam encostados à direita, com as unidades alinhadas. A média fica com uma casa decimal, 98.3, e o valor guardado em `media` não muda: o formato só muda o que se escreve.

O `sum` com a list comprehension soma as vidas, e o `len` conta os Pokémon. Com uma equipa vazia, esta divisão rebentava com `ZeroDivisionError`, o caso vazio da parte 3.

<details>
<summary>Para ires mais longe: o sinal de igual numa f-string</summary>

Com um `=` depois do nome, a f-string escreve o nome e o valor: `f"{media=}"` dá `media=98.33333333333333`. Serve para ver o valor de uma variável enquanto procuras um erro, sem escrever o nome duas vezes.

</details>

### O PEP 8, o estilo comum do Python

Cada programador tem os seus hábitos: dois espaços ou quatro, nomes com maiúsculas ou com traços baixos, linhas em branco ou nenhuma. Num projeto com várias pessoas, ou ao ler o código de outros, cada mudança de estilo obriga a parar.

O **PEP 8** é o guia de estilo oficial do código Python. PEP quer dizer, em inglês, "Python Enhancement Proposal", uma proposta de melhoria do Python, e o PEP 8 é o oitavo. Diz como se escrevem os nomes, os espaços, as linhas e as importações, para todo o código Python se parecer.

O ginásio segue o PEP 8 nestes pontos:

| O que o PEP 8 pede | No ginásio |
| --- | --- |
| Quatro espaços por nível de indentação | Todos os blocos |
| Funções, métodos e variáveis em minúsculas, com traços baixos | `escolher_pokemon`, `com_vida` |
| Classes com cada palavra a começar por maiúscula | `PokemonFogo`, `SemPokemonComVida` |
| Constantes em maiúsculas | `VIDA_MAXIMA`, `TAMANHO_MAXIMO_DA_EQUIPA` |
| Duas linhas em branco entre classes, uma entre métodos | Todo o `pokemon.py` |
| As importações no início: primeiro as da biblioteca do Python, depois uma linha em branco e as dos nossos ficheiros | `logging`, `dataclasses` e `typing`; depois `erros` e `pokemon` |
| Espaços à volta do `=` de uma atribuição, e nenhum no `=` de um argumento com nome | `com_vida = ...` e `key=lambda ...` |
| Comparar com o `None` usando `is` | `atacante is None` |

O PEP 8 pede também linhas com 79 caracteres, no máximo. Algumas linhas do ginásio passam disso, como a do `raise EquipaCheia`, para cada mensagem ficar inteira numa linha. O próprio PEP 8 diz que uma equipa pode combinar outras regras, desde que todo o projeto as siga. Dentro de um projeto, a coerência conta mais do que o guia.

O PEP 8 diz ainda que uma lambda não se guarda numa variável. Uma linha como `ataque_de = lambda pokemon: pokemon.ataque` escreve-se com `def`: dá-se um nome à função, e ela pode ter docstring.

### O âmbito: onde cada nome existe

No `Lider`, o nome `pokemon` aparece dentro da lambda, `lambda pokemon: pokemon.vida`, e no `Treinador`, dentro da list comprehension. Nos testes e na demonstração há outras variáveis com nomes parecidos. Para não se misturarem, cada nome tem o seu âmbito.

O âmbito, em inglês "scope", de um nome é a parte do programa onde ele existe. Já o deste no 10.º ano, com as funções. Um nome criado dentro de uma função é local: existe só enquanto ela corre, e desaparece quando ela acaba. Um nome criado no topo do ficheiro, como o `TAMANHO_MAXIMO_DA_EQUIPA`, é global, e as funções e os métodos podem lê-lo.

O parâmetro de uma lambda é local à lambda, como o de uma função. A variável de uma list comprehension também é local, e só existe dentro dos parênteses retos:

```python
# ambito.py: a variável de uma list comprehension só existe lá dentro.
from pokemon import PokemonAgua, PokemonFogo

equipa = [PokemonFogo("Charmander", 0, 40), PokemonAgua("Squirtle", 100, 30)]
nomes = [pokemon.nome for pokemon in equipa]
print(nomes)
print(pokemon.nome)
```

```text
['Charmander', 'Squirtle']
Traceback (most recent call last):
  File ".../ambito.py", line 7, in <module>
    print(pokemon.nome)
          ^^^^^^^
NameError: name 'pokemon' is not defined
```

Com um `for`, é diferente. Com um ciclo `for pokemon in equipa:` no lugar da list comprehension, a variável continua a existir depois do ciclo, com o último valor. Um `print(pokemon.nome)` a seguir ao ciclo escreve `Squirtle`. A list comprehension não deixa nomes espalhados pelo resto do programa.

Há um erro de âmbito que aparece mesmo. Uma função que tenta mudar uma variável global, com uma atribuição, cria sem querer uma variável local com o mesmo nome:

```python
# contador.py: uma função que tenta mudar uma variável de fora.
combates = 0


def registar_combate():
    """Conta mais um combate."""
    combates = combates + 1


registar_combate()
print(combates)
```

```text
Traceback (most recent call last):
  File ".../contador.py", line 10, in <module>
    registar_combate()
    ~~~~~~~~~~~~~~~~^^
  File ".../contador.py", line 7, in registar_combate
    combates = combates + 1
               ^^^^^^^^
UnboundLocalError: cannot access local variable 'combates' where it is not associated with a value
```

Como a função atribui um valor a `combates`, o Python trata `combates` como local em toda a função. Ao calcular `combates + 1`, a local ainda não tem valor. A mensagem diz isso mesmo: não se pode usar a variável local antes de ela ter um valor.

A palavra `global`, do 10.º ano, resolvia o erro, mas espalha o estado pelo programa. O ginásio guarda o estado nos objetos. Os combates estão em `self.combates`, e cada método muda o atributo do seu próprio objeto. Fora das classes, a outra saída é uma função que devolve o valor novo, com `return`.

## Exemplo guiado: a escolha do líder, do ciclo ao max

### O problema

> Reescreve o `escolher_pokemon` do `Lider` de forma idiomática, sem mudar o comportamento, com os testes do tema 05 a confirmá-lo.

Parte-se do `ginasio.py` da pasta 05 dos exemplos, com o ciclo do início deste guia. Junta-se primeiro ao `Treinador` o `pokemons_com_vida` da parte 1. O `Lider` herda-o, e pode usá-lo.

### O que o método promete

A docstring promete o Pokémon com mais vida e, se estão todos KO, `None`. Os testes do tema 05 juntam um terceiro caso, a equipa vazia, que também dá `None`. Há um quarto caso que nenhum teste cobre: o empate. Com o `>` do ciclo, um Pokémon só toma o lugar do escolhido se tiver mais vida, e por isso, num empate, fica o primeiro.

| Caso | Equipa | O que o método devolve |
| --- | --- | --- |
| Normal | Starmie com 90, Staryu com 120 | A Staryu |
| Todos KO | Psyduck com 0, Goldeen com 0 | `None` |
| Vazia | Nenhum Pokémon | `None` |
| Empate | Starmie com 90, Staryu com 90 | A Starmie, a primeira |

### Antes de mexer, os testes passam

Com o `pokemons_com_vida` no `Treinador`, `python3 -m pytest` diz `22 passed`. O método novo ainda não muda nada, porque ninguém o chama. Os três testes do líder são os do exemplo guiado do guia 05: `test_o_lider_escolhe_o_pokemon_com_mais_vida`, `test_o_lider_com_todos_ko_nao_escolhe_nenhum` e `test_o_lider_com_a_equipa_vazia_nao_escolhe_nenhum`.

### Primeira mudança: só os Pokémon com vida

O ciclo tem dois `if`, e o de fora só deixa passar os Pokémon com vida. É o que o `pokemons_com_vida` já faz. A primeira mudança é só essa:

```python
        com_vida = self.pokemons_com_vida()
        escolhido = None
        for pokemon in com_vida:
            if escolhido is None or pokemon.vida > escolhido.vida:
                escolhido = pokemon
        return escolhido
```

O ciclo percorre só os Pokémon com vida, e o `if` de fora desaparece. `python3 -m pytest` diz `22 passed`.

### Segunda mudança: o max com uma lambda

O que sobra do ciclo procura o Pokémon com mais vida, que é o trabalho do `max` com uma chave. A chave é a vida, numa lambda:

```python
        com_vida = self.pokemons_com_vida()
        return max(com_vida, key=lambda pokemon: pokemon.vida)
```

Com esta versão, `python3 -m pytest` acaba assim:

```text
FAILED test_ginasio.py::test_o_lider_com_todos_ko_nao_escolhe_nenhum - ValueE...
FAILED test_ginasio.py::test_o_lider_com_a_equipa_vazia_nao_escolhe_nenhum - ...
========================= 2 failed, 20 passed in 0.03s =========================
```

Nos pormenores das duas falhas, a linha `E` é `ValueError: max() iterable argument is empty`. Nos dois testes, a lista dos Pokémon com vida está vazia: num, porque estão todos KO; no outro, porque a equipa não tem ninguém. O ciclo devolvia `None` nestes casos, e o `max` rebenta. A rede apanhou a mudança de comportamento.

### Terceira mudança: a guarda

O caso vazio precisa de uma guarda, com o operador condicional e o valor de verdade da lista, como no `Treinador`. A versão final, a da pasta 02, leva um comentário a dizer porquê:

```python
        com_vida = self.pokemons_com_vida()
        # O max compara os Pokémon pelo que a lambda devolve, a vida. Numa lista
        # vazia, o max dá erro: por isso o operador condicional vem primeiro.
        return max(com_vida, key=lambda pokemon: pokemon.vida) if com_vida else None
```

`python3 -m pytest` volta a dizer `22 passed`. A demonstração do ginásio não serve aqui para comparar, porque a Misty dela é um `Treinador`, e não um `Lider`. São os testes que confirmam.

### Comparar o antes e o depois

| Caso | O ciclo | O max com a guarda |
| --- | --- | --- |
| Normal | A Staryu | A Staryu |
| Todos KO | `None` | `None`, pela guarda |
| Vazia | `None` | `None`, pela guarda |
| Empate | A Starmie, a primeira | A Starmie: o `max` devolve o primeiro dos maiores |

Os quatro casos dão o mesmo, também o empate, que nenhum teste confirma. O método passou de seis linhas de corpo, com dois `if` dentro de um ciclo, para duas. A última lê-se como a docstring: o Pokémon com mais vida, se houver algum com vida, senão `None`.

A escolha tem um custo: quem lê tem de conhecer o `max` com chave, a lambda e o operador condicional. Para quem os conhece, a versão nova diz a regra; o ciclo obrigava a segui-la passo a passo.

## Erros frequentes

### O if antes do for na list comprehension

A linha `[pokemon if pokemon.vida > 0 for pokemon in equipa]` dá `SyntaxError`. O filtro de uma list comprehension vem no fim, depois do `for`. Com o `if` no início, o Python lê-o como o início de um operador condicional, e fica à espera do `else`. Escreve `[pokemon for pokemon in equipa if pokemon.vida > 0]`.

### Parênteses curvos em vez de retos

Com `(pokemon for pokemon in equipa if pokemon.vida > 0)`, o resultado não é uma lista. O `print` mostra uma coisa como `<generator object <genexpr> at 0x...>`, e o `len` dá `TypeError: object of type 'generator' has no len()`. Uma list comprehension escreve-se entre parênteses retos.

### Um return dentro da lambda

A linha `key=lambda pokemon: return pokemon.vida` dá `SyntaxError: invalid syntax`. Uma lambda devolve sozinha o valor da expressão, e o `return` não cabe lá. Escreve `key=lambda pokemon: pokemon.vida`.

### Chamar a função na chave

Com `max(equipa, key=ataque_de())`, os parênteses chamam o `ataque_de` sem nenhum Pokémon, e a mensagem é `TypeError: ataque_de() missing 1 required positional argument: 'pokemon'`. A chave entrega-se sem parênteses, `key=ataque_de`, e é o `max` que a chama com cada elemento. Com `key=pokemon.ataque`, sem lambda, o erro é outro, `NameError: name 'pokemon' is not defined`: fora de uma lambda, não há nenhum `pokemon`.

### Esquecer de importar o Optional

Sem a linha `from typing import Optional` no `ginasio.py`, o programa para logo ao ler o ficheiro, com `NameError: name 'Optional' is not defined`, e o pytest para sem correr nenhum teste. No Python 3.14, o programa corre na mesma, mas nas versões anteriores não. Importa-o sempre, para o ficheiro correr em todas as versões, também nos computadores da escola. O mesmo vale para a classe `Pokemon`, que o `ginasio.py` passa a importar por causa das anotações.

## Palavras novas deste guia

- Python idiomático: código escrito com as formas que a linguagem tem para cada tarefa, como fazem os programadores que a usam todos os dias.
- List comprehension: uma expressão entre parênteses retos que constrói uma lista nova a partir de outra, numa só linha, como `[pokemon for pokemon in equipa if pokemon.vida > 0]`.
- Operador condicional: uma expressão que escolhe um de dois valores, `valor_se_verdade if condição else valor_se_falso`.
- Valor de verdade: o que um valor conta num `if`; o zero, o `None` e o que está vazio contam como falsos.
- Comparação encadeada: duas comparações juntas sem o `and`, como `0 <= vida <= 150`.
- Chave: a função que se dá ao `max`, com `key=`, e que diz o valor pelo qual cada elemento se compara.
- Lambda: uma função sem nome, escrita numa só expressão, como `lambda pokemon: pokemon.vida`.
- Caso vazio: o caso em que a coleção não tem nenhum elemento.
- Guarda: uma condição que vem antes de uma operação que falha com o caso vazio, e que decide o que dar nesse caso.
- Anotação de retorno: o tipo do valor que uma função devolve, escrito depois de `->`, no `def`.
- Validação em execução: código que confirma, quando o programa corre, que um valor cumpre uma regra, e o recusa ou corrige se não cumprir.
- Especificação de formato: o código que vem depois dos dois pontos, dentro das chavetas de uma f-string, como `:.1f`.
- PEP 8: o guia de estilo oficial do código Python.

## O que vem a seguir

No tema seguinte, a iteração e os geradores, o combate do ginásio passa a fazer-se turno a turno, com um gerador que produz um turno de cada vez.

## Para saber mais

- [List Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions): a list comprehension no tutorial oficial do Python, com mais exemplos, em inglês.
- [Truth Value Testing](https://docs.python.org/3/library/stdtypes.html#truth-value-testing): a lista completa dos valores que contam como falsos, na documentação oficial, em inglês.
- [Lambda Expressions](https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions): a lambda no tutorial oficial, em inglês.
- [Function Annotations](https://docs.python.org/3/tutorial/controlflow.html#function-annotations): as anotações dos parâmetros e do retorno, no tutorial oficial, em inglês.
- [PEP 8](https://peps.python.org/pep-0008/): o guia de estilo completo, com exemplos do que fazer e do que evitar, em inglês.
- [Formatted String Literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals): as f-strings e as especificações de formato, no tutorial oficial, em inglês.

![Rodapé](../../imagens/rodape.png)
