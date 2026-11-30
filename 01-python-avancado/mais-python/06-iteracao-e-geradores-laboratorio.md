![Cabeçalho](../../imagens/cabecalho.png)

# Laboratório: Iteração, geração e dinamismo proporcional

## O que vais construir

Vais pôr o combate do ginásio Pokémon a andar turno a turno, com um gerador, e dar ao ataque um decorador que escreve no registo. Partes da versão 02 do ginásio e acabas com a pasta igual à versão 06 dos exemplos, com 25 testes a passar:

```text
ginasio-com-geradores/
├── anunciadores.py
├── erros.py
├── ginasio.py
├── pokemon.py
├── test_ginasio.py
└── test_pokemon.py
```

O `python3 ginasio.py` mostra sempre os mesmos combates. O que muda vê-se na consola do Python, onde pedes os turnos um a um.

1. [Fase 1: O for pede os valores um a um](#fase-1-o-for-pede-os-valores-um-a-um)
2. [Fase 2: Um objeto que se percorre com for](#fase-2-um-objeto-que-se-percorre-com-for)
3. [Fase 3: Uma função com yield é um gerador](#fase-3-uma-função-com-yield-é-um-gerador)
4. [Fase 4: Um gerador só trabalha quando lhe pedem](#fase-4-um-gerador-só-trabalha-quando-lhe-pedem)
5. [Fase 5: O itertools: contar sem fim e cortar](#fase-5-o-itertools-contar-sem-fim-e-cortar)
6. [Fase 6: O combater consome os turnos](#fase-6-o-combater-consome-os-turnos)
7. [Fase 7: Um decorador com uma função de dentro](#fase-7-um-decorador-com-uma-função-de-dentro)
8. [Fase 8: Introspeção: perguntar a um objeto o que ele é](#fase-8-introspeção-perguntar-a-um-objeto-o-que-ele-é)

## O que precisas

- O Python 3.9 ou mais recente, que confirmas com `python3 --version`. No Windows, onde o comando pode ser `py`, troca o `python3` por `py` em todos os comandos.
- O VS Code, onde editas os ficheiros e usas o terminal.
- O pytest, que confirmas com `python3 -m pytest --version`. Se a resposta for `No module named pytest`, segue o passo 4 de [Preparar o projeto](../laboratorios/05-testes-com-pytest-laboratorio.md#preparar-o-projeto) do laboratório do tema 05, que o instala.
- Os seis ficheiros da [pasta 02 dos exemplos](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/), que copias na preparação.

## Preparar o projeto

1. Cria uma pasta nova, `ginasio-com-geradores`, onde guardas os trabalhos da disciplina, fora da pasta do repositório dos alunos. Abre-a no VS Code, com a opção `Open Folder...` do menu File, e abre um terminal no menu Terminal, com a opção New Terminal. Escreve `pwd`. O que deves ver: o caminho da tua pasta, a acabar em `ginasio-com-geradores`.

2. Copia para a pasta os seis ficheiros da versão 02: o [`pokemon.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/pokemon.py), o [`erros.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/erros.py), o [`anunciadores.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/anunciadores.py), o [`ginasio.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/ginasio.py), o [`test_pokemon.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/test_pokemon.py) e o [`test_ginasio.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/test_ginasio.py). Abre cada um, copia o conteúdo todo, cria no painel Explorer um ficheiro com o mesmo nome, cola e guarda. Usa os dos exemplos, e não os teus, porque são eles que dão as saídas deste laboratório.

3. Corre a demonstração do ginásio:

   ```bash
   python3 ginasio.py
   ```

   O que deves ver: os dois combates do Ash contra a Misty, as linhas do registo e o histórico. A última linha é `Ash continua com 2 Pokémon; Misty continua com 1.` Esta é a saída que tem de se manter até ao fim. Se aparecer outra coisa, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

4. Corre os testes:

   ```bash
   python3 -m pytest
   ```

   No Windows, com o `py`, o comando é `py -m pytest`.

   O que deves ver, na última linha: `22 passed`. São os testes que confirmam que o ginásio funciona antes de lhe mexeres, e que vais voltar a correr depois de cada mudança.

## Fase 1: O for pede os valores um a um

Fazes à mão, na consola do Python, o que o `for` faz por dentro: pedes um iterador com o `iter` e os valores com o `next`. Rever: [O for pede os valores um a um](06-iteracao-e-geradores.md#o-for-pede-os-valores-um-a-um).

1. Abre a consola do Python, no terminal do VS Code, na pasta do projeto. A consola corre cada linha que escreves, logo que carregas em Enter, e mostra o valor dela por baixo, sem precisares de `print`.

   ```bash
   python3
   ```

   No Windows, o comando é `py`.

   O que deves ver: duas ou três linhas com a versão do Python e, por baixo, o sinal `>>>`, à espera de uma linha.

2. Escreve as linhas que começam por `>>>`, sem o `>>>`, uma de cada vez, e carrega em Enter no fim de cada uma. As três primeiras importam as classes e criam o Ash com dois Pokémon. As outras pedem um iterador da equipa e os dois primeiros Pokémon, um a um.

   ```text
   >>> from ginasio import Treinador
   >>> from pokemon import PokemonFogo, PokemonPlanta
   >>> ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)])
   >>> iterador = iter(ash.equipa)
   >>> next(iterador).nome
   'Charmander'
   >>> next(iterador).nome
   'Bulbasaur'
   ```

   Cada `next` entrega o Pokémon seguinte, e o `.nome` mostra o nome dele, entre plicas, porque é um texto.

3. A equipa só tem dois Pokémon. Antes de pedires o terceiro, prevê o que vai acontecer. Depois, escreve a mesma linha outra vez:

   ```text
   >>> next(iterador).nome
   Traceback (most recent call last):
     File "<python-input-6>", line 1, in <module>
       next(iterador).nome
       ~~~~^^^^^^^^^^
   StopIteration
   ```

   A terceira chamada já não encontra nenhum Pokémon e lança o `StopIteration`. Com o Python 3.9, a linha `File` diz `"<stdin>"`, e não aparecem as duas linhas seguintes, a do código e a dos `~` e `^`; o resto é igual.

4. O `list` percorre o que recebe, como um `for`. Experimenta dar-lhe o próprio treinador:

   ```text
   >>> list(ash)
   Traceback (most recent call last):
     File "<python-input-7>", line 1, in <module>
       list(ash)
       ~~~~^^^^^
   TypeError: 'Treinador' object is not iterable
   ```

   O treinador ainda não se percorre: o Python não sabe que iterador lhe há de pedir.

5. Sai da consola:

   ```text
   >>> exit()
   ```

   O que deves ver: o terminal de antes, sem o `>>>`.

### Paragem 1

Os ficheiros não mudaram. Fizeste à mão o que o `for` faz com uma lista, e viste que o treinador ainda não se percorre.

Pensa antes de continuares: o `for` também chama o `next` até receber o `StopIteration`. Porque é que nunca viste esta exceção num `for`? A resposta: o `for` apanha o `StopIteration` e acaba o ciclo, sem mostrar nada.

## Fase 2: Um objeto que se percorre com for

Dás ao `Treinador` o método `__iter__`, que entrega um iterador da equipa, e o treinador passa a percorrer-se com `for`. Rever: [Um objeto que se percorre com for](06-iteracao-e-geradores.md#um-objeto-que-se-percorre-com-for).

1. O método novo tem a anotação `Iterator`, que vem do módulo `typing`. No `ginasio.py`, troca a linha `from typing import Optional` por esta:

   ```python
   from typing import Iterator, Optional
   ```

2. Na classe `Treinador`, a seguir ao método `capturar`, acrescenta o `__iter__`, com uma linha em branco antes:

   ```python
       def __iter__(self) -> Iterator[Pokemon]:
           """Devolve um iterador da equipa: é o que deixa escrever for pokemon in treinador."""
           return iter(self.equipa)
   ```

   O `__iter__` pede o iterador à lista da equipa e entrega-o a quem percorre o treinador.

3. Guarda o ficheiro e abre a consola outra vez, com `python3`. A consola só lê o `ginasio.py` no primeiro `import`, e por isso uma consola aberta antes da mudança continuava com o treinador antigo. Escreve:

   ```text
   >>> from ginasio import Treinador
   >>> from pokemon import PokemonFogo, PokemonPlanta
   >>> ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)])
   >>> [pokemon.nome for pokemon in ash]
   ['Charmander', 'Bulbasaur']
   >>> charmander = ash.equipa[0]
   >>> charmander in ash
   True
   >>> exit()
   ```

   A comprehension percorre o treinador. O `in` também: procura o Charmander percorrendo a equipa pelo `__iter__`. Se aparecer `TypeError: 'Treinador' object is not iterable`, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

4. O próprio treinador pode agora usar o seu `__iter__`. No método `pokemons_com_vida`, troca o comentário e o `return`:

   ```python
           # A list comprehension faz numa linha o que o ciclo com append fazia:
           # um Pokémon por cada um da equipa, só se tiver vida.
           return [pokemon for pokemon in self.equipa if pokemon.vida > 0]
   ```

   por estas duas linhas, que percorrem o `self`:

   ```python
           # O for percorre o próprio treinador, que entrega a equipa pelo __iter__.
           return [pokemon for pokemon in self if pokemon.vida > 0]
   ```

5. No fim do `test_ginasio.py`, com duas linhas em branco antes, acrescenta um teste que confirma que o treinador se percorre pela ordem da captura:

   ```python
   def test_um_treinador_percorre_se_com_for():
       """O for de um treinador entrega os Pokémon da equipa, pela ordem da captura."""
       charmander = PokemonFogo("Charmander", 90, 40)
       bulbasaur = PokemonPlanta("Bulbasaur", 110, 25, 20)
       ash = Treinador.com_equipa("Ash", [charmander, bulbasaur])
       assert [pokemon for pokemon in ash] == [charmander, bulbasaur]
   ```

   Corre `python3 -m pytest`. O que deves ver, na última linha: `23 passed`. Os 22 testes antigos continuam a passar, e o novo também.

6. Provoca um erro de propósito. No `__iter__`, troca `return iter(self.equipa)` por `return self.equipa`, guarda e corre outra vez `python3 -m pytest`. O que deves ver, na última linha: `7 failed, 16 passed`. Nas falhas, aparece `TypeError: iter() returned non-iterator of type 'list'`: a lista é iterável, mas o `__iter__` tem de devolver um iterador. Repõe o `return iter(self.equipa)`, guarda e confirma que voltam os `23 passed`.

### Paragem 2

O treinador percorre-se com `for`, e o `python3 -m pytest` dá `23 passed`. A classe `Treinador` completa, como deve estar agora:

```python
class Treinador:
    """Um treinador tem uma equipa de Pokémon (agregação)."""

    def __init__(self, nome: str) -> None:
        """Cria um treinador com um nome e a equipa vazia."""
        self.nome = nome
        # AGREGAÇÃO: a equipa começa vazia e recebe Pokémon que já existiam.
        self.equipa: list[Pokemon] = []

    @classmethod
    def com_equipa(cls, nome: str, pokemons: list[Pokemon]) -> "Treinador":
        """Cria um treinador da classe cls, já com os Pokémon da lista na equipa.

        É um construtor alternativo. Em Treinador.com_equipa(...), cls é
        Treinador; em Lider.com_equipa(...), cls é Lider, e o objeto criado
        é um Lider.
        """
        treinador = cls(nome)
        for pokemon in pokemons:
            treinador.capturar(pokemon)
        return treinador

    def capturar(self, pokemon: Pokemon) -> None:
        """Junta à equipa um Pokémon que foi criado fora do treinador.

        Se a equipa já tem TAMANHO_MAXIMO_DA_EQUIPA Pokémon, não junta nada e
        lança EquipaCheia.
        """
        if len(self.equipa) >= TAMANHO_MAXIMO_DA_EQUIPA:
            raise EquipaCheia(f"{self.nome} já tem {TAMANHO_MAXIMO_DA_EQUIPA} Pokémon e não pode capturar {pokemon.nome}.")
        self.equipa.append(pokemon)

    def __iter__(self) -> Iterator[Pokemon]:
        """Devolve um iterador da equipa: é o que deixa escrever for pokemon in treinador."""
        return iter(self.equipa)

    def pokemons_com_vida(self) -> list[Pokemon]:
        """Devolve uma lista nova com os Pokémon da equipa que ainda podem lutar."""
        # O for percorre o próprio treinador, que entrega a equipa pelo __iter__.
        return [pokemon for pokemon in self if pokemon.vida > 0]

    def escolher_pokemon(self) -> Optional[Pokemon]:
        """Devolve o primeiro Pokémon da equipa que ainda pode lutar, ou None."""
        com_vida = self.pokemons_com_vida()
        # Uma lista vazia conta como falso: sem Pokémon com vida, devolve None.
        return com_vida[0] if com_vida else None
```

A equipa continua guardada na lista, mas quem percorre o treinador já não precisa de saber disso. O `__iter__` é a porta por onde o `for` chega à equipa, de fora e de dentro da classe.

Pensa antes de continuares: o `escolher_pokemon` não mudou. Porque é que o erro do passo 6 o fez falhar também? A resposta: o `escolher_pokemon` chama o `pokemons_com_vida`, que agora percorre o `self` e, por isso, chama o `__iter__`. Seis das sete falhas passam por aí: os combates e as escolhas do líder. A sétima é o teste novo do passo 5, que percorre o treinador diretamente.

## Fase 3: Uma função com yield é um gerador

Escreves o método `turnos` do `Ginasio`, um gerador que faz um ataque por cada pedido e entrega o turno. Rever: [Uma função com yield é um gerador](06-iteracao-e-geradores.md#uma-função-com-yield-é-um-gerador), [O que o gerador promete](06-iteracao-e-geradores.md#o-que-o-gerador-promete), onde se explica o tuplo, e [Alternar os turnos](06-iteracao-e-geradores.md#alternar-os-turnos).

1. O gerador conta os turnos com o `itertools.count`, que conta sem fim. No início do `ginasio.py`, antes da linha `import logging`, acrescenta:

   ```python
   import itertools
   ```

2. Na classe `Ginasio`, a seguir ao método `combater` e antes do `mostrar_historico`, acrescenta o `turnos`, com uma linha em branco antes. A docstring já diz como o combate acaba; a linha que o faz acabar entra no passo 4.

   ```python
       def turnos(self, atacante: Pokemon, defensor: Pokemon) -> Iterator[tuple[int, Pokemon, Pokemon]]:
           """Gerador: faz o combate um turno de cada vez, a começar pelo atacante.

           Em cada turno, um Pokémon ataca o outro, e o gerador entrega um tuplo
           (número do turno, quem atacou, quem foi atacado). Acaba quando o
           atacado fica KO. Criar o gerador não faz nenhum ataque: cada turno só
           acontece quando alguém pede o seguinte, com next ou com um for.
           """
           # O itertools.count(1) conta 1, 2, 3, ... sem fim: é o return que para.
           for numero in itertools.count(1):
               # Nos turnos ímpares ataca o atacante; nos pares, o defensor.
               quem, alvo = (atacante, defensor) if numero % 2 == 1 else (defensor, atacante)
               quem.atacar(alvo)
               yield numero, quem, alvo
   ```

   O `yield` está depois do ataque: o turno que entrega já aconteceu. Os três valores a seguir ao `yield` vão juntos, num tuplo.

3. Guarda e abre a consola. As linhas seguintes criam o ginásio de Cerulean, com a Misty e a Starmie, e um Charmander, e pedem cinco turnos ao gerador. O `[0]` no fim de cada `next` mostra só o primeiro valor do tuplo, o número do turno.

   ```text
   >>> from ginasio import Ginasio, Lider
   >>> from pokemon import PokemonAgua, PokemonFogo
   >>> cerulean = Ginasio("Cerulean", Lider.com_equipa("Misty", [PokemonAgua("Starmie", 90, 35)]))
   >>> charmander = PokemonFogo("Charmander", 90, 40)
   >>> starmie = cerulean.lider.escolher_pokemon()
   >>> turnos = cerulean.turnos(charmander, starmie)
   >>> next(turnos)[0]
   Charmander ataca Starmie e tira 40 de vida.
   Starmie tem 50/150 de vida.
   1
   >>> next(turnos)[0]
   É super eficaz!
   Starmie ataca Charmander e tira 70 de vida.
   Charmander tem 20/150 de vida.
   2
   >>> next(turnos)[0]
   Charmander ataca Starmie e tira 40 de vida.
   Starmie tem 10/150 de vida.
   3
   >>> next(turnos)[0]
   É super eficaz!
   Starmie ataca Charmander e tira 70 de vida.
   Charmander está KO (0/150).
   4
   >>> next(turnos)[0]
   Charmander está KO e não pode atacar.
   5
   >>> exit()
   ```

   Até ao quarto turno, o combate está certo, e o Charmander fica KO no quarto. O quinto não devia existir: o `count` não tem fim, e o gerador continua, com o Charmander KO a tentar atacar. Num `for`, este combate nunca acabava.

4. O combate acaba quando o atacado fica KO. Logo a seguir à linha do `yield`, com a mesma indentação, acrescenta:

   ```python
               if alvo.vida == 0:
                   return
   ```

   O `return` acaba o gerador: a seguir, qualquer `next` recebe o `StopIteration`.

5. Guarda, abre a consola e escreve as mesmas linhas do passo 3. Se a seta para cima do teclado te mostrar as linhas da consola anterior, usa-a; senão, escreve-as outra vez. Até ao quarto turno, tudo fica igual. O que deves ver no quinto pedido:

   ```text
   >>> next(turnos)[0]
   Traceback (most recent call last):
     File "<python-input-10>", line 1, in <module>
       next(turnos)[0]
       ~~~~^^^^^^^^
   StopIteration
   ```

   O gerador entregou o turno do KO e, no pedido seguinte, acabou. Sai da consola com `exit()`.

### Paragem 3

O `Ginasio` tem um gerador de turnos que para no KO. O `combater` ainda não o usa, por isso o `python3 -m pytest` continua a dar `23 passed`.

Pensa antes de continuares: porque é que a verificação do KO vem a seguir ao `yield`, e não antes dele? A resposta: assim, o turno do KO também é entregue. Com o `return` antes do `yield`, quem pede os turnos nunca recebia o quarto, o turno que acabou o combate.

## Fase 4: Um gerador só trabalha quando lhe pedem

Confirmas, na consola e num teste, que criar o gerador não faz nenhum ataque. Rever: [Um gerador só trabalha quando lhe pedem](06-iteracao-e-geradores.md#um-gerador-só-trabalha-quando-lhe-pedem).

1. Abre a consola. Depois de criares o gerador, a linha `charmander.vida, starmie.vida` mostra as duas vidas juntas, num tuplo. Antes de a escreveres, prevê quanta vida tem cada um.

   ```text
   >>> from ginasio import Ginasio, Lider
   >>> from pokemon import PokemonAgua, PokemonFogo
   >>> cerulean = Ginasio("Cerulean", Lider.com_equipa("Misty", [PokemonAgua("Starmie", 90, 35)]))
   >>> charmander = PokemonFogo("Charmander", 90, 40)
   >>> starmie = cerulean.lider.escolher_pokemon()
   >>> turnos = cerulean.turnos(charmander, starmie)
   >>> charmander.vida, starmie.vida
   (90, 90)
   >>> cerulean.turnos(charmander, starmie)
   <generator object Ginasio.turnos at 0x10a46fa40>
   >>> charmander.vida, starmie.vida
   (90, 90)
   >>> next(turnos)[0]
   Charmander ataca Starmie e tira 40 de vida.
   Starmie tem 50/150 de vida.
   1
   >>> charmander.vida, starmie.vida
   (90, 50)
   >>> exit()
   ```

   Os dois ainda têm 90: criar o gerador não fez nenhum ataque. A segunda chamada ao `turnos`, sem guardar o resultado, mostra só o objeto gerador; o número depois de `at` muda de vez para vez. Só o `next` fez o primeiro ataque.

2. No fim do `test_ginasio.py`, com duas linhas em branco antes, acrescenta o teste que guarda esta regra. Usa a fixture `cerulean`, que já está no ficheiro:

   ```python
   def test_criar_os_turnos_nao_faz_nenhum_ataque(cerulean):
       """O gerador só ataca quando se pede um turno: criá-lo não muda a vida de ninguém."""
       charmander = PokemonFogo("Charmander", 90, 40)
       starmie = cerulean.lider.escolher_pokemon()
       turnos = cerulean.turnos(charmander, starmie)
       assert (charmander.vida, starmie.vida) == (90, 90)
       # O primeiro turno é o do atacante: o Charmander tira 40 à Starmie.
       assert next(turnos) == (1, charmander, starmie)
       assert (charmander.vida, starmie.vida) == (90, 50)
   ```

   Corre `python3 -m pytest`. O que deves ver, na última linha: `24 passed`.

### Paragem 4

Um teste confirma que o gerador não ataca antes de lhe pedirem um turno, e o `python3 -m pytest` dá `24 passed`.

Pensa antes de continuares: um programa cria o gerador de turnos e nunca lhe pede nada. Quantos ataques acontecem? A resposta: nenhum. O corpo do `turnos` só corre com um `next` ou com um `for`, e sem pedidos nem chega à primeira linha.

## Fase 5: O itertools: contar sem fim e cortar

Usas o `itertools.islice` para ver só os primeiros turnos de um combate, sem o levar até ao fim. Rever: [O itertools: contar sem fim e cortar](06-iteracao-e-geradores.md#o-itertools-contar-sem-fim-e-cortar).

1. Abre a consola. As linhas seguintes cortam o gerador nos dois primeiros turnos, e depois pedem-nos com uma comprehension, que desfaz cada tuplo e guarda só o número:

   ```text
   >>> import itertools
   >>> from ginasio import Ginasio, Lider
   >>> from pokemon import PokemonAgua, PokemonFogo
   >>> cerulean = Ginasio("Cerulean", Lider.com_equipa("Misty", [PokemonAgua("Starmie", 90, 35)]))
   >>> charmander = PokemonFogo("Charmander", 90, 40)
   >>> starmie = cerulean.lider.escolher_pokemon()
   >>> primeiros = itertools.islice(cerulean.turnos(charmander, starmie), 2)
   >>> charmander.vida, starmie.vida
   (90, 90)
   >>> [numero for numero, quem, alvo in primeiros]
   Charmander ataca Starmie e tira 40 de vida.
   Starmie tem 50/150 de vida.
   É super eficaz!
   Starmie ataca Charmander e tira 70 de vida.
   Charmander tem 20/150 de vida.
   [1, 2]
   >>> charmander.vida, starmie.vida
   (20, 50)
   ```

   Criar o `islice` não pediu nada ao gerador. A comprehension pediu os turnos, e o `islice` só deixou passar dois: o combate ficou em pausa no turno 2.

2. Na mesma consola, corta também o `count`, para veres os cinco primeiros números:

   ```text
   >>> list(itertools.islice(itertools.count(1), 5))
   [1, 2, 3, 4, 5]
   >>> exit()
   ```

   O `count` sozinho nunca acaba, e por isso não se escreve `list(itertools.count(1))`. Essa lista nunca fica completa, e a consola fica presa a ocupar memória até carregares em Ctrl+C.

### Paragem 5

Os ficheiros não mudaram nesta fase. Viste um combate parado a meio, com o `islice`, e o `count` cortado nos primeiros números.

Pensa antes de continuares: porque é que o Charmander ficou com 20 de vida, e não com 0? A resposta: o `islice` só pediu dois turnos. O terceiro e o quarto, o do KO, nunca foram pedidos, e por isso nunca aconteceram.

## Fase 6: O combater consome os turnos

O `combater` passa a pedir os turnos ao gerador, em vez de fazer o combate num `while True`. Rever: [O combater consome os turnos](06-iteracao-e-geradores.md#o-combater-consome-os-turnos).

1. No método `combater`, troca o ciclo `while True` inteiro:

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

   por estas linhas:

   ```python
           # O for pede os turnos ao gerador, um de cada vez, até ele acabar.
           # Cada turno já fez o seu ataque: aqui não há mais nada a fazer.
           for _turno in self.turnos(atacante, defensor):
               pass
           vencedor = desafiante if defensor.vida == 0 else self.lider
   ```

   O corpo do `for` só tem o `pass`, a instrução que não faz nada, porque cada turno já fez o seu ataque. Quando o gerador acaba, um dos dois está KO, e o operador condicional escolhe o vencedor.

2. Guarda e corre a demonstração:

   ```bash
   python3 ginasio.py
   ```

   O que deves ver: a mesma saída do passo 3 de [Preparar o projeto](#preparar-o-projeto), linha a linha. Os combates fazem-se agora turno a turno, mas quem os vê não nota a diferença.

3. No fim do `test_ginasio.py`, com duas linhas em branco antes, acrescenta o teste que confirma que os turnos alternam e acabam no KO:

   ```python
   def test_os_turnos_alternam_e_acabam_no_ko(cerulean):
       """Os turnos alternam entre os dois Pokémon, e o último é o do KO."""
       charmander = PokemonFogo("Charmander", 90, 40)
       starmie = cerulean.lider.escolher_pokemon()
       turnos = list(cerulean.turnos(charmander, starmie))
       # A Starmie tira 70 por ataque (água contra fogo): o Charmander cai no turno 4.
       assert [(numero, quem.nome) for numero, quem, _alvo in turnos] == [
           (1, "Charmander"), (2, "Starmie"), (3, "Charmander"), (4, "Starmie")]
       assert charmander.vida == 0
   ```

   Corre `python3 -m pytest`. O que deves ver, na última linha: `25 passed`. Os 22 testes do início continuam a passar, com o combate feito de outra maneira: são eles que garantem que o comportamento se manteve.

4. A docstring do início do `ginasio.py` diz o que mudou em cada tema. Troca a linha `E duas coisas do tema 04, e o que mudou no tema 02:` por esta:

   ```text
   E duas coisas do tema 04, e o que mudou nos temas 02 e 06:
   ```

   Depois, a seguir ao ponto que começa por `- No tema 02,` e antes da linha em branco, acrescenta este ponto:

   ```text
   - No tema 06, um treinador percorre-se com for, porque tem o método __iter__,
     e o combate faz-se turno a turno com um gerador, o método turnos, que só
     faz o turno seguinte quando lho pedem.
   ```

5. Provoca um erro de propósito: apaga a linha do `pass`, guarda e corre `python3 ginasio.py`. O que deves ver, na última linha: `IndentationError: expected an indented block after 'for' statement on line 167`. No Python 3.9, a mensagem acaba em `expected an indented block`. Um `for` precisa de pelo menos uma linha no corpo, e é para isso que o `pass` lá está. Repõe o `pass` e guarda.

### Paragem 6

O combate faz-se turno a turno, o `python3 ginasio.py` mostra a saída do início e o `python3 -m pytest` dá `25 passed`. Os dois métodos do `Ginasio` que mudaram, como devem estar agora:

```python
    def combater(self, desafiante: Treinador) -> None:
        """Um combate entre o Pokémon escolhido por cada treinador.

        Se um dos dois não tem Pokémon com vida, não há combate: lança
        SemPokemonComVida, e o ginásio fica como estava.
        """
        atacante = desafiante.escolher_pokemon()
        defensor = self.lider.escolher_pokemon()
        if atacante is None or defensor is None:
            logger.warning(f"Combate recusado em {self.cidade}: {desafiante.nome} contra {self.lider.nome}, sem Pokémon com vida.")
            raise SemPokemonComVida(f"Não há combate em {self.cidade}: um dos treinadores não tem Pokémon com vida.")
        if desafiante not in self.desafiantes:
            self.desafiantes.append(desafiante)
        logger.info(f"Combate em {self.cidade}: {desafiante.nome} com {atacante.nome} contra {self.lider.nome} com {defensor.nome}.")
        logger.debug(f"Vida no início: {atacante.nome} {atacante.vida}, {defensor.nome} {defensor.vida}.")
        print(f"\n=== {desafiante.nome} desafia {self.lider.nome} no ginásio de {self.cidade} ===")
        # O for pede os turnos ao gerador, um de cada vez, até ele acabar.
        # Cada turno já fez o seu ataque: aqui não há mais nada a fazer.
        for _turno in self.turnos(atacante, defensor):
            pass
        vencedor = desafiante if defensor.vida == 0 else self.lider
        # O registo nasce aqui dentro: é o ginásio que o cria e o guarda.
        self.combates.append(Combate(desafiante.nome, atacante.nome, vencedor.nome))
        logger.info(f"Fim do combate em {self.cidade}: venceu {vencedor.nome}.")

    def turnos(self, atacante: Pokemon, defensor: Pokemon) -> Iterator[tuple[int, Pokemon, Pokemon]]:
        """Gerador: faz o combate um turno de cada vez, a começar pelo atacante.

        Em cada turno, um Pokémon ataca o outro, e o gerador entrega um tuplo
        (número do turno, quem atacou, quem foi atacado). Acaba quando o
        atacado fica KO. Criar o gerador não faz nenhum ataque: cada turno só
        acontece quando alguém pede o seguinte, com next ou com um for.
        """
        # O itertools.count(1) conta 1, 2, 3, ... sem fim: é o return que para.
        for numero in itertools.count(1):
            # Nos turnos ímpares ataca o atacante; nos pares, o defensor.
            quem, alvo = (atacante, defensor) if numero % 2 == 1 else (defensor, atacante)
            quem.atacar(alvo)
            yield numero, quem, alvo
            if alvo.vida == 0:
                return
```

O `combater` decide quem combate e regista o resultado, e o `turnos` faz os ataques, um por pedido. O `for` do `combater` é quem vai pedindo, até o gerador acabar no KO.

Pensa antes de continuares: o que faz o `for` do `combater` com os tuplos que o gerador entrega? A resposta: nada. Só precisa que os turnos aconteçam, e o sublinhado no início de `_turno` diz a quem lê que a variável não se usa.

## Fase 7: Um decorador com uma função de dentro

Escreves, no `pokemon.py`, o decorador `registar_ataque`, que devolve uma função de dentro, e pões o `atacar` a escrever no registo antes de cada ataque. Rever: [Um decorador com uma função de dentro](06-iteracao-e-geradores.md#um-decorador-com-uma-função-de-dentro).

1. A docstring do início do `pokemon.py` também diz o que mudou em cada tema. A seguir ao parágrafo que começa por `Versão do tema 02:`, com uma linha em branco antes, acrescenta:

   ```text
   Versão do tema 06: o método atacar ganha o decorador registar_ataque, escrito
   neste ficheiro, que deixa no registo uma linha antes de cada ataque.
   ```

2. O decorador escreve com um logger, como o ginásio. Logo a seguir à docstring, antes da linha `VIDA_MINIMA = 0`, acrescenta o `import`, com uma linha em branco depois:

   ```python
   import logging
   ```

   A seguir à linha `ATAQUE_MAXIMO = 50`, com uma linha em branco antes, acrescenta o logger:

   ```python
   logger = logging.getLogger(__name__)
   ```

3. Começa pela versão mais pequena do decorador, que ainda não regista nada: a função de dentro só chama o método original. A seguir à linha do logger, e antes da `class Pokemon:`, com duas linhas em branco antes e duas depois, acrescenta:

   ```python
   def registar_ataque(metodo):
       """Decorador: devolve uma versão do método que escreve no registo antes de atacar.

       O metodo é o atacar(self, alvo) de um Pokémon. A função de dentro, que o
       decorador devolve, recebe os mesmos parâmetros, escreve a linha no registo
       e chama o método original, que continua a fazer o ataque.
       """
       def atacar_com_registo(self, alvo):
           """Escreve no registo quem ataca quem e faz o ataque."""
           # O método original corre aqui, com os mesmos argumentos.
           return metodo(self, alvo)
       return atacar_com_registo
   ```

4. Na classe `Pokemon`, na linha por cima do `def atacar`, com a mesma indentação, acrescenta o decorador. O início do método fica assim:

   ```python
       @registar_ataque
       def atacar(self, alvo: "Pokemon") -> None:
           """Ataca outro Pokémon e tira-lhe a vida calculada por calcular_dano."""
   ```

   Guarda e corre `python3 -m pytest`, que tem de continuar a dar `25 passed`. Os ataques passam todos pela função de dentro, que por enquanto só chama o `atacar` original, e por isso nada muda.

5. Agora a função de dentro escreve no registo. Logo a seguir à docstring dela, `"""Escreve no registo quem ataca quem e faz o ataque."""`, acrescenta, com a mesma indentação:

   ```python
           logger.debug(f"{self.nome} ({self.vida}) vai atacar {alvo.nome} ({alvo.vida}).")
   ```

   Guarda e corre `python3 ginasio.py`. O que deves ver: a mesma saída de sempre, sem nenhuma linha nova. A demonstração configura o registo com o nível `INFO`, e as mensagens de `DEBUG` ficam escondidas.

6. Para veres as linhas do decorador, liga o `DEBUG` na consola. O `basicConfig` sem o `format` escreve cada linha do registo como `DEBUG:pokemon:` seguido da mensagem. Abre a consola e escreve:

   ```text
   >>> import logging
   >>> logging.basicConfig(level=logging.DEBUG)
   >>> from ginasio import Ginasio, Lider
   >>> from pokemon import PokemonAgua, PokemonFogo
   >>> cerulean = Ginasio("Cerulean", Lider.com_equipa("Misty", [PokemonAgua("Starmie", 90, 35)]))
   >>> charmander = PokemonFogo("Charmander", 90, 40)
   >>> starmie = cerulean.lider.escolher_pokemon()
   >>> turnos = cerulean.turnos(charmander, starmie)
   >>> next(turnos)[0]
   DEBUG:pokemon:Charmander (90) vai atacar Starmie (90).
   Charmander ataca Starmie e tira 40 de vida.
   Starmie tem 50/150 de vida.
   1
   >>> next(turnos)[0]
   DEBUG:pokemon:Starmie (50) vai atacar Charmander (90).
   É super eficaz!
   Starmie ataca Charmander e tira 70 de vida.
   Charmander tem 20/150 de vida.
   2
   >>> exit()
   ```

   Cada turno começa pela linha do decorador, com as vidas de antes do golpe. O `pokemon` do meio é o nome do logger, o do ficheiro onde o decorador está. Se as linhas de `DEBUG` não aparecerem, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

7. Provoca um erro de propósito: apaga a última linha do decorador, `return atacar_com_registo`, guarda e corre `python3 -m pytest`. O que deves ver, na última linha: `7 failed, 18 passed`. Nas falhas, aparece `TypeError: 'NoneType' object is not callable`. Sem o `return`, o decorador devolve `None`, e o nome `atacar` passa a guardar `None`, que não se pode chamar. Repõe a linha, guarda e confirma que voltam os `25 passed`.

### Paragem 7

O `atacar` de todos os Pokémon escreve no registo antes de cada ataque, e o `python3 -m pytest` dá `25 passed`. O início do `pokemon.py`, a seguir à docstring, como deve estar agora:

```python
import logging

VIDA_MINIMA = 0
VIDA_MAXIMA = 150
ATAQUE_MINIMO = 1
ATAQUE_MAXIMO = 50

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


class Pokemon:
    """Classe-mãe: o que todos os Pokémon têm e sabem fazer."""
```

Mais abaixo, na mesma classe, o `atacar` tem o `@registar_ataque` na linha de cima, e o corpo dele não mudou. O decorador corre uma vez, quando a classe é lida, e a função de dentro corre em cada ataque.

Pensa antes de continuares: num combate de quatro turnos, quantas vezes corre o `registar_ataque`, e quantas vezes corre o `atacar_com_registo`? A resposta: o `registar_ataque` corre uma só vez, quando o Python lê a classe `Pokemon`, no `import`. O `atacar_com_registo` corre quatro vezes, uma por ataque.

## Fase 8: Introspeção: perguntar a um objeto o que ele é

Perguntas aos objetos do ginásio, na consola, o que eles são, e confirmas o que o decorador mudou. Rever: [Introspeção: perguntar a um objeto o que ele é](06-iteracao-e-geradores.md#introspeção-perguntar-a-um-objeto-o-que-ele-é).

1. Abre a consola e escreve:

   ```text
   >>> from ginasio import Ginasio, Lider, Treinador
   >>> from pokemon import Pokemon, PokemonAgua, PokemonFogo
   >>> Pokemon.atacar.__name__
   'atacar_com_registo'
   >>> Pokemon.atacar.__doc__
   'Escreve no registo quem ataca quem e faz o ataque.'
   >>> cerulean = Ginasio("Cerulean", Lider.com_equipa("Misty", [PokemonAgua("Starmie", 90, 35)]))
   >>> turnos = cerulean.turnos(PokemonFogo("Charmander", 90, 40), cerulean.lider.escolher_pokemon())
   >>> type(turnos).__name__
   'generator'
   >>> hasattr(cerulean.lider, "__iter__"), hasattr(cerulean, "__iter__")
   (True, False)
   >>> isinstance(cerulean.lider, Treinador)
   True
   >>> exit()
   ```

   O `atacar` da classe tem o nome e a docstring da função de dentro: foi ela que ficou com o nome, por causa do decorador. O `turnos` devolve um gerador. A Misty, como qualquer treinador, tem o `__iter__`, e o ginásio não tem. A Misty é um `Lider` e, por herança, um `Treinador`.

2. Confirma, uma última vez, que tudo funciona. Corre `python3 -m pytest`, que deve dar `25 passed`, e `python3 ginasio.py`, que deve acabar em `Ash continua com 2 Pokémon; Misty continua com 1.`

### Paragem 8

Os teus seis ficheiros estão iguais aos da [pasta 06 dos exemplos](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/), também nos comentários e nas docstrings. Se quiseres confirmar, abre um ficheiro teu e o mesmo ficheiro dos exemplos lado a lado.

Pensa antes de continuares: porque é que o `Pokemon.atacar.__name__` não dá `atacar`? A resposta: o `@registar_ataque` fez `atacar = registar_ataque(atacar)`, e o decorador devolveu a função de dentro, o `atacar_com_registo`. O nome `atacar` guarda essa função, e é o nome dela que aparece.

## Se alguma coisa falhar

Primeiro, três verificações rápidas:

1. Estás na pasta certa? O `pwd` tem de acabar em `ginasio-com-geradores`. Se não acabar, abre a pasta no VS Code, com o menu File, Open Folder, e abre um terminal novo.
2. Guardaste o ficheiro? No VS Code, um ficheiro por guardar tem um círculo no separador, em vez da cruz.
3. A consola foi aberta depois da última mudança? A consola só lê os ficheiros no primeiro `import`. Depois de mudares um ficheiro, sai com `exit()` e abre-a outra vez.

### `No module named pytest`

Falta o pytest no Python que corre o comando. Instala-o como no passo 4 de [Preparar o projeto](../laboratorios/05-testes-com-pytest-laboratorio.md#preparar-o-projeto), no laboratório do tema 05, com `python3 -m pip install pytest`.

### `ModuleNotFoundError: No module named 'ginasio'`, na consola

A consola foi aberta noutra pasta, sem o `ginasio.py`. Sai com `exit()`, confirma a pasta com o `pwd` e abre a consola outra vez, na pasta do projeto.

### `Use exit() or Ctrl-D (i.e. EOF) to exit`

Escreveste `exit` sem os parênteses, no Python 3.9. A mensagem quer dizer "usa exit() ou Ctrl-D para sair". Escreve `exit()`. No Python 3.13 e mais recentes, o `exit` sem parênteses também funciona.

### A consola continua a dizer `'Treinador' object is not iterable`

A consola foi aberta antes de guardares o `__iter__`, ou o ficheiro não foi guardado. Guarda o `ginasio.py`, sai da consola com `exit()` e abre-a outra vez.

### `TypeError: iter() returned non-iterator of type 'list'`

O `__iter__` devolve a lista, com `return self.equipa`. Tem de devolver um iterador: `return iter(self.equipa)`.

### `NameError: name 'Iterator' is not defined`

Falta o `Iterator` na linha do `typing`, que tem de ser `from typing import Iterator, Optional`. No Python 3.9, o erro aparece logo ao importar o `ginasio.py`, e o pytest para com `ERROR collecting`. No Python 3.14, as anotações só se leem quando alguém as pede: o erro não aparece, e os testes passam. Mesmo assim, a linha tem de ficar certa, para o ficheiro funcionar nas outras versões.

### `NameError: name 'itertools' is not defined`

Falta a linha `import itertools` no início do `ginasio.py`. No Python 3.14, a mensagem continua com `Did you forget to import 'itertools'?`, "esqueceste-te de importar o itertools?". O erro só aparece quando se pede o primeiro turno, porque só aí corre a linha do `count`.

### O quinto `next` da fase 3 dá `StopIteration`

Acrescentaste as duas linhas do `return` antes do passo 4. O gerador já para no KO, e o passo 5 mostra isso mesmo: segue para a paragem 3.

### `IndentationError` no `ginasio.py`

Uma linha nova ficou com a indentação errada. Os métodos da classe começam com 4 espaços, o corpo deles com 8, e o corpo do `for` do `turnos` com 12. Confirma a linha que a mensagem aponta e a de cima. Se a mensagem disser `expected an indented block`, falta o `pass` no `for` do `combater`.

### `TypeError: 'NoneType' object is not callable`

Falta o `return atacar_com_registo` na última linha do decorador, com 4 espaços de indentação, alinhado com o `def` da função de dentro.

### `TypeError: atacar_com_registo() takes 1 positional argument but 2 were given`

A função de dentro não tem o `self`. Tem de ser `def atacar_com_registo(self, alvo):`, com os mesmos parâmetros do `atacar`, porque fica no lugar dele. Nas versões recentes do Python, como a 3.14, a mensagem começa por `registar_ataque.<locals>.atacar_com_registo()`; no Python 3.9, só por `atacar_com_registo()`.

### As linhas de `DEBUG` não aparecem na consola

O `basicConfig` só faz efeito na primeira vez que é chamado em cada consola. Se o chamaste antes sem o `level=logging.DEBUG`, ou com um engano, a segunda chamada não muda nada. Sai com `exit()`, abre a consola outra vez e escreve as linhas do passo 6 da fase 7 pela ordem.

### O `python3 ginasio.py` não para

O `return` do `turnos` não está lá, ou ficou fora do `for`, e o combate continua depois do KO. Carrega em Ctrl+C para parar o programa e confirma as duas linhas do passo 4 da fase 3, logo a seguir ao `yield`.

## Desafios

Faz os desafios numa cópia da pasta, `ginasio-desafios`, para a pasta do laboratório ficar igual à versão 06.

1. Quantos turnos dura um combate? Num programa novo, `quantos_turnos.py`, conta os turnos de um combate do Charmander contra a Starmie, com o `sum` e uma expressão geradora, sem construir nenhuma lista. O programa escreve `O combate durou 4 turnos.` no fim dos ataques. Pista: cada turno conta como 1.
2. O decorador diz como ficou o alvo. Depois de cada ataque, o registo ganha uma segunda linha de `DEBUG`, como `Starmie ficou com 50.`, a seguir às mensagens do ataque. Pista: o que vem depois da chamada ao método original corre depois do ataque.
3. O `DEBUG` só num combate. Escreve um gestor de contexto, `registo_em_debug`, e usa-o na demonstração do `ginasio.py`, para o primeiro combate mostrar as linhas de `DEBUG` e o segundo não. Pista: um gerador com um só `yield`, o `@contextmanager` do `contextlib`, e um `finally` que repõe o nível.

## Antes de terminares

- [ ] O `python3 -m pytest` dá `25 passed`.
- [ ] O `python3 ginasio.py` mostra os mesmos combates do início e acaba em `Ash continua com 2 Pokémon; Misty continua com 1.`
- [ ] O treinador percorre-se com `for`, e o `turnos` é um gerador que para no KO.
- [ ] O `atacar` tem o decorador `registar_ataque`, e as linhas de `DEBUG` aparecem quando o nível é `DEBUG`.
- [ ] Entregas o `ginasio.py`, o `pokemon.py` e o `test_ginasio.py`, como o professor indicar.

![Rodapé](../../imagens/rodape.png)
