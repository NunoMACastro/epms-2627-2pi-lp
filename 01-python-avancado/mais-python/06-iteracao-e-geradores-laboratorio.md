![Cabeçalho](../../imagens/cabecalho.png)

# Laboratório: Iteração, geração e dinamismo proporcional

## O que vais construir

Vais pôr o combate do ginásio Pokémon a andar turno a turno, com um gerador, e dar ao ataque um decorador que escreve no registo. Partes da versão 02 do ginásio e acabas com o código da versão 06 dos exemplos, com 25 testes a passar:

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

1. Cria uma pasta nova, `ginasio-com-geradores`, fora da pasta do repositório dos alunos. Abre-a no VS Code e abre lá um terminal: o `pwd` mostra um caminho que acaba em `ginasio-com-geradores`.

2. Copia para a pasta os seis ficheiros da versão 02: o [`pokemon.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/pokemon.py), o [`erros.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/erros.py), o [`anunciadores.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/anunciadores.py), o [`ginasio.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/ginasio.py), o [`test_pokemon.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/test_pokemon.py) e o [`test_ginasio.py`](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/test_ginasio.py). Usa os dos exemplos, e não os teus, porque são eles que dão as saídas deste laboratório.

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

1. Abre a consola do Python, no terminal do VS Code, na pasta do projeto. A consola corre cada linha que escreves, logo que carregas em Enter, e, se ela tiver um valor, mostra-o por baixo, sem precisares de `print`.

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

   A terceira chamada já não encontra nenhum Pokémon e lança o `StopIteration`. Um `for` também a recebe, e é com ela que sabe que acabou. Com o Python 3.9, a linha `File` diz `"<stdin>"`, e não aparecem as duas linhas seguintes, a do código e a dos `~` e `^`; o resto é igual.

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

## Fase 2: Um objeto que se percorre com for

Dás ao `Treinador` o método `__iter__`, que entrega um iterador da equipa, e o treinador passa a percorrer-se com `for`. Rever: [Um objeto que se percorre com for](06-iteracao-e-geradores.md#um-objeto-que-se-percorre-com-for).

1. O método novo tem a anotação `Iterator`, que vem do módulo `typing`. No `ginasio.py`, troca a linha `from typing import Optional` por esta:

   ```python
   from typing import Iterator, Optional
   ```

2. Na classe `Treinador`, a seguir ao método `capturar`, acrescenta o `__iter__`:

   ```python
       def __iter__(self) -> Iterator[Pokemon]:
           """Devolve um iterador da equipa: é o que deixa escrever for pokemon in treinador."""
           return iter(self.equipa)
   ```

   O `__iter__` pede o iterador à lista da equipa e entrega-o a quem percorre o treinador. As linhas em branco, aqui e nos passos que se seguem, são as do PEP 8: uma entre métodos, e duas entre funções e classes.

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

5. No fim do `test_ginasio.py`, acrescenta um teste que confirma que o treinador se percorre pela ordem da captura:

   ```python
   def test_um_treinador_percorre_se_com_for():
       """O for de um treinador entrega os Pokémon da equipa, pela ordem da captura."""
       charmander = PokemonFogo("Charmander", 90, 40)
       bulbasaur = PokemonPlanta("Bulbasaur", 110, 25, 20)
       ash = Treinador.com_equipa("Ash", [charmander, bulbasaur])
       assert [pokemon for pokemon in ash] == [charmander, bulbasaur]
   ```

   Corre `python3 -m pytest`. O que deves ver, na última linha: `23 passed`. Os 22 testes antigos continuam a passar, e o novo também.

6. Provoca um erro de propósito. No `__iter__`, troca `return iter(self.equipa)` por `return self.equipa`, guarda e corre outra vez `python3 -m pytest`. O que deves ver, na última linha: `7 failed, 16 passed`. Nas falhas, aparece `TypeError: iter() returned non-iterator of type 'list'`: a lista é iterável, mas o `__iter__` tem de devolver um iterador. Seis das sete falhas são de combates e de escolhas do líder, que passam pelo `pokemons_com_vida`. A sétima é a do teste novo. Repõe o `return iter(self.equipa)`, guarda e confirma que voltam os `23 passed`.

### Paragem 2

O treinador percorre-se com `for`, e o `python3 -m pytest` dá `23 passed`. Para conferires a classe `Treinador`, compara-a com a do [`ginasio.py` da pasta 06 dos exemplos](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/ginasio.py).

A equipa continua guardada na lista, mas quem percorre o treinador já não precisa de saber disso. O `__iter__` é a porta por onde o `for` chega à equipa, de fora e de dentro da classe.

## Fase 3: Uma função com yield é um gerador

Escreves o método `turnos` do `Ginasio`, um gerador que faz um ataque por cada pedido e entrega o turno. Rever: [Uma função com yield é um gerador](06-iteracao-e-geradores.md#uma-função-com-yield-é-um-gerador), [O que o gerador promete](06-iteracao-e-geradores.md#o-que-o-gerador-promete), onde se explica o tuplo, e [Alternar os turnos](06-iteracao-e-geradores.md#alternar-os-turnos).

1. O gerador conta os turnos com o `itertools.count`, que conta sem fim. Rever: [O itertools: contar sem fim e cortar](06-iteracao-e-geradores.md#o-itertools-contar-sem-fim-e-cortar). No início do `ginasio.py`, antes da linha `import logging`, acrescenta:

   ```python
   import itertools
   ```

2. Na classe `Ginasio`, a seguir ao método `combater` e antes do `mostrar_historico`, acrescenta o `turnos`. A docstring já diz como o combate acaba; a linha que o faz acabar entra no passo 4.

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

3. Para experimentares o gerador, precisas de um ginásio, de um Charmander e de um Starmie. Vais fazê-lo várias vezes. Para não repetires essas linhas, guarda-as num ficheiro, o `combate.py`, que apagas no fim do laboratório:

   ```python
   # combate.py: prepara um combate, para a consola. Apaga-o no fim.
   from ginasio import Ginasio, Lider
   from pokemon import PokemonAgua, PokemonFogo

   cerulean = Ginasio("Cerulean", Lider.com_equipa("Misty", [PokemonAgua("Starmie", 90, 35)]))
   charmander = PokemonFogo("Charmander", 90, 40)
   starmie = cerulean.lider.escolher_pokemon()
   turnos = cerulean.turnos(charmander, starmie)
   ```

   Com o `-i`, o Python corre o ficheiro e abre a consola a seguir, com as variáveis dele já criadas:

   ```bash
   python3 -i combate.py
   ```

   Pede cinco turnos ao gerador. O `[0]` no fim de cada `next` mostra só o primeiro valor do tuplo, o número do turno.

   ```text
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

   O `return` acaba o gerador: o `next` que lá chega recebe o `StopIteration`, e os seguintes também.

5. Guarda, corre outra vez `python3 -i combate.py` e pede os cinco turnos. Até ao quarto, tudo fica igual. O que deves ver no quinto pedido:

   ```text
   >>> next(turnos)[0]
   Traceback (most recent call last):
     File "<python-input-4>", line 1, in <module>
       next(turnos)[0]
       ~~~~^^^^^^^^
   StopIteration
   ```

   O gerador entregou o turno do KO e, no pedido seguinte, acabou. Sai da consola com `exit()`.

6. Experimenta pôr a paragem no sítio errado. Passa as duas linhas do `if alvo.vida == 0:` e do `return` para antes do `yield`, guarda e pede quatro turnos, com `python3 -i combate.py`. Antes do quarto, prevê o que aparece. O que deves ver no quarto pedido: o ataque que deixa o Charmander KO e, logo a seguir, o `StopIteration`. O ataque aconteceu, mas quem pediu os turnos nunca recebeu o que acabou o combate. Volta a pôr as duas linhas a seguir ao `yield`, e confirma que o quarto pedido dá `4`.

### Paragem 3

O `Ginasio` tem um gerador de turnos que para no KO. O `combater` ainda não o usa, por isso o `python3 -m pytest` continua a dar `23 passed`.

## Fase 4: Um gerador só trabalha quando lhe pedem

Confirmas, na consola e num teste, que criar o gerador não faz nenhum ataque. Rever: [Um gerador só trabalha quando lhe pedem](06-iteracao-e-geradores.md#um-gerador-só-trabalha-quando-lhe-pedem).

1. Corre `python3 -i combate.py`, que cria o gerador `turnos`. A linha `charmander.vida, starmie.vida` mostra as duas vidas juntas, num tuplo. Antes de a escreveres, prevê quanta vida tem cada um.

   ```text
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

2. No fim do `test_ginasio.py`, acrescenta o teste que guarda esta regra. Usa a fixture `cerulean`, que já está no ficheiro:

   ```python
   def test_criar_os_turnos_nao_faz_nenhum_ataque(cerulean):
       """O gerador só ataca quando se pede um turno: criá-lo não muda a vida de ninguém."""
       charmander = PokemonFogo("Charmander", 90, 40)
       starmie = cerulean.lider.escolher_pokemon()
       turnos = cerulean.turnos(charmander, starmie)
       assert (charmander.vida, starmie.vida) == (90, 90)
       # O primeiro turno é o do atacante: o Charmander tira 40 ao Starmie.
       assert next(turnos) == (1, charmander, starmie)
       assert (charmander.vida, starmie.vida) == (90, 50)
   ```

   Corre `python3 -m pytest`. O que deves ver, na última linha: `24 passed`.

### Paragem 4

Um teste confirma que o gerador não ataca antes de lhe pedirem um turno, e o `python3 -m pytest` dá `24 passed`.

## Fase 5: O itertools: contar sem fim e cortar

Usas o `itertools.islice` para ver só os primeiros turnos de um combate, sem o levar até ao fim. Rever: [O itertools: contar sem fim e cortar](06-iteracao-e-geradores.md#o-itertools-contar-sem-fim-e-cortar).

1. Corre `python3 -i combate.py`. As linhas seguintes cortam o gerador nos dois primeiros turnos, e depois pedem-nos com uma comprehension, que desfaz cada tuplo e guarda só o número:

   ```text
   >>> import itertools
   >>> primeiros = itertools.islice(turnos, 2)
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

   Criar o `islice` não pediu nada ao gerador. A comprehension pediu os turnos, e o `islice` só deixou passar dois: o combate ficou em pausa no turno 2. O terceiro e o quarto, o do KO, nunca foram pedidos, e por isso nunca aconteceram.

2. Na mesma consola, corta também o `count`, para veres os cinco primeiros números:

   ```text
   >>> list(itertools.islice(itertools.count(1), 5))
   [1, 2, 3, 4, 5]
   >>> exit()
   ```

   O `count` sozinho nunca acaba, e por isso não se escreve `list(itertools.count(1))`. Essa lista nunca fica completa, e a consola fica presa a ocupar memória até carregares em Ctrl+C.

### Paragem 5

Os ficheiros não mudaram nesta fase. Viste um combate parado a meio, com o `islice`, e o `count` cortado nos primeiros números.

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

   O corpo do `for` só tem o `pass`, a instrução que não faz nada, porque cada turno já fez o seu ataque. O sublinhado no início de `_turno` diz a quem lê que a variável não se usa. Quando o gerador acaba, um dos dois está KO, e o operador condicional escolhe o vencedor.

2. Guarda e corre a demonstração:

   ```bash
   python3 ginasio.py
   ```

   O que deves ver: a mesma saída do passo 3 de [Preparar o projeto](#preparar-o-projeto), linha a linha. Os combates fazem-se agora turno a turno, mas quem os vê não nota a diferença.

3. No fim do `test_ginasio.py`, acrescenta o teste que confirma que os turnos alternam e acabam no KO:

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

   Corre `python3 -m pytest`. O que deves ver, na última linha: `25 passed`. Os 22 testes do início continuam a passar, com o combate feito de outra maneira: são eles que garantem que o comportamento se manteve.

4. Provoca um erro de propósito: apaga a linha do `pass`, guarda e corre `python3 ginasio.py`. O que deves ver, na última linha: `IndentationError: expected an indented block after 'for' statement on line 164`. No Python 3.9, a mensagem acaba em `expected an indented block`. Um `for` precisa de pelo menos uma linha no corpo, e é para isso que o `pass` lá está. Repõe o `pass` e guarda.

### Paragem 6

O combate faz-se turno a turno, o `python3 ginasio.py` mostra a saída do início e o `python3 -m pytest` dá `25 passed`. Confere o `combater` e o `turnos` com os da [pasta 06 dos exemplos](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/ginasio.py).

O `combater` decide quem combate e regista o resultado, e o `turnos` faz os ataques, um por pedido. O `for` do `combater` é quem vai pedindo, até o gerador acabar no KO.

## Fase 7: Um decorador com uma função de dentro

Escreves, no `pokemon.py`, o decorador `registar_ataque`, que devolve uma função de dentro, e pões o `atacar` a escrever no registo antes de cada ataque. Rever: [Um decorador com uma função de dentro](06-iteracao-e-geradores.md#um-decorador-com-uma-função-de-dentro).

1. O decorador escreve com um logger, como o ginásio. Logo a seguir à docstring, antes da linha `VIDA_MINIMA = 0`, acrescenta o `import`:

   ```python
   import logging
   ```

   A seguir à linha `ATAQUE_MAXIMO = 50`, acrescenta o logger:

   ```python
   logger = logging.getLogger(__name__)
   ```

2. Começa pela versão mais pequena do decorador, que ainda não regista nada: a função de dentro só chama o método original. A seguir à linha do logger, e antes da `class Pokemon:`, acrescenta:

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

3. Na classe `Pokemon`, na linha por cima do `def atacar`, com a mesma indentação, acrescenta o decorador. O início do método fica assim:

   ```python
       @registar_ataque
       def atacar(self, alvo: "Pokemon") -> None:
           """Ataca outro Pokémon e tira-lhe a vida calculada por calcular_dano."""
   ```

   Guarda e corre `python3 -m pytest`, que tem de continuar a dar `25 passed`. Os ataques passam todos pela função de dentro, que por enquanto só chama o `atacar` original, e por isso nada muda.

4. Agora a função de dentro escreve no registo. Logo a seguir à docstring dela, `"""Escreve no registo quem ataca quem e faz o ataque."""`, acrescenta, com a mesma indentação:

   ```python
           logger.debug(f"{self.nome} ({self.vida}) vai atacar {alvo.nome} ({alvo.vida}).")
   ```

   Guarda e corre `python3 ginasio.py`. O que deves ver: a mesma saída de sempre, sem nenhuma linha nova. A demonstração configura o registo com o nível `INFO`, e as mensagens de `DEBUG` ficam escondidas.

5. Para veres as linhas do decorador, liga o `DEBUG` na consola. O `basicConfig` sem o `format` escreve cada linha do registo como `DEBUG:pokemon:` seguido da mensagem. Corre `python3 -i combate.py` e escreve:

   ```text
   >>> import logging
   >>> logging.basicConfig(level=logging.DEBUG)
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

   Cada turno começa pela linha do decorador, com as vidas de antes do golpe. O `registar_ataque` correu uma só vez, quando o Python leu a classe, e a função de dentro corre em cada ataque. O `pokemon` do meio é o nome do logger, o do ficheiro onde o decorador está. Se as linhas de `DEBUG` não aparecerem, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

6. Provoca um erro de propósito: apaga a última linha do decorador, `return atacar_com_registo`, guarda e corre `python3 -m pytest`. O que deves ver, na última linha: `7 failed, 18 passed`. Nas falhas, aparece `TypeError: 'NoneType' object is not callable`. Sem o `return`, o decorador devolve `None`, e o nome `atacar` passa a guardar `None`, que não se pode chamar. Repõe a linha, guarda e confirma que voltam os `25 passed`.

### Paragem 7

O `atacar` de todos os Pokémon escreve no registo antes de cada ataque, e o `python3 -m pytest` dá `25 passed`. Confere o início do `pokemon.py` com o da [pasta 06 dos exemplos](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/pokemon.py).

O `atacar` tem o `@registar_ataque` na linha de cima, e o corpo dele não mudou.

## Fase 8: Introspeção: perguntar a um objeto o que ele é

Perguntas aos objetos do ginásio, na consola, o que eles são, e confirmas o que o decorador mudou. Rever: [Introspeção: perguntar a um objeto o que ele é](06-iteracao-e-geradores.md#introspeção-perguntar-a-um-objeto-o-que-ele-é).

1. Corre `python3 -i combate.py` e escreve:

   ```text
   >>> from ginasio import Treinador
   >>> from pokemon import Pokemon
   >>> Pokemon.atacar.__name__
   'atacar_com_registo'
   >>> Pokemon.atacar.__doc__
   'Escreve no registo quem ataca quem e faz o ataque.'
   >>> type(turnos).__name__
   'generator'
   >>> hasattr(cerulean.lider, "__iter__"), hasattr(cerulean, "__iter__")
   (True, False)
   >>> isinstance(cerulean.lider, Treinador)
   True
   >>> exit()
   ```

   O `atacar` da classe tem o nome e a docstring da função de dentro: foi ela que ficou com o nome, por causa do decorador. O `turnos` devolve um gerador. A Misty, como qualquer treinador, tem o `__iter__`, e o ginásio não tem. A Misty é um `Lider` e, por herança, um `Treinador`.

2. Confirma, uma última vez, que tudo funciona. Corre `python3 -m pytest`, que deve dar `25 passed`, e `python3 ginasio.py`, que deve acabar em `Ash continua com 2 Pokémon; Misty continua com 1.` As experiências acabaram: apaga o `combate.py`.

### Paragem 8

O código dos teus seis ficheiros está igual ao da [pasta 06 dos exemplos](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/). Só o texto do início do `ginasio.py` e do `pokemon.py` é diferente. Se quiseres confirmar, abre um ficheiro teu e o mesmo ficheiro dos exemplos lado a lado.

## Se alguma coisa falhar

Primeiro, três verificações rápidas:

1. Estás na pasta certa? O `pwd` tem de acabar em `ginasio-com-geradores`. Se não acabar, abre a pasta no VS Code e abre lá um terminal novo.
2. Guardaste o ficheiro? O Python lê os ficheiros como estão no disco.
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

Acrescentaste as duas linhas do `return` antes do passo 4. O gerador já para no KO, e o passo 5 mostra isso mesmo: segue para o passo 6.

### `IndentationError` no `ginasio.py`

Uma linha nova ficou com a indentação errada. Os métodos da classe começam com 4 espaços, o corpo deles com 8, e o corpo do `for` do `turnos` com 12. Confirma a linha que a mensagem aponta e a de cima. Se a mensagem acabar em `after 'for' statement`, falta o `pass` no `for` do `combater`. Se acabar em `after 'if' statement`, o `return` do `turnos` precisa de mais 4 espaços do que o `if`. No Python 3.9, a mensagem não diz qual é: vê a linha apontada.

### `TypeError: 'NoneType' object is not callable`

Falta o `return atacar_com_registo` na última linha do decorador, com 4 espaços de indentação, alinhado com o `def` da função de dentro.

### `TypeError: atacar_com_registo() takes 1 positional argument but 2 were given`

A função de dentro não tem o `self`. Tem de ser `def atacar_com_registo(self, alvo):`, com os mesmos parâmetros do `atacar`, porque fica no lugar dele. Nas versões recentes do Python, como a 3.14, a mensagem começa por `registar_ataque.<locals>.atacar_com_registo()`; no Python 3.9, só por `atacar_com_registo()`.

### As linhas de `DEBUG` não aparecem na consola

O `basicConfig` só faz efeito na primeira vez que é chamado em cada consola. Se o chamaste antes sem o `level=logging.DEBUG`, ou com um engano, a segunda chamada não muda nada. Sai com `exit()`, abre a consola outra vez e escreve as linhas do passo 5 da fase 7 pela ordem.

### O `python3 ginasio.py` não para

O `return` do `turnos` não está lá, ou ficou fora do `for`, e o combate continua depois do KO. Carrega em Ctrl+C para parar o programa e confirma as duas linhas do passo 4 da fase 3, logo a seguir ao `yield`.

## Desafios

Faz os desafios numa cópia da pasta, `ginasio-desafios`. Se a cópia trouxer uma pasta `__pycache__`, apaga-a, porque guarda os caminhos da pasta antiga.

1. Quantos turnos dura um combate? Num programa novo, `quantos_turnos.py`, conta os turnos de um combate com o `sum` e uma expressão geradora, sem construir nenhuma lista. O Charmander tem 90 de vida e 40 de ataque, e o Starmie, 90 e 35. O programa escreve `O combate durou 4 turnos.` no fim dos ataques. Pista: cada turno conta como 1.
2. O decorador diz como ficou o alvo. Depois de cada ataque, o registo ganha uma segunda linha de `DEBUG`, como `Starmie ficou com 50.`, a seguir às mensagens do ataque. Pista: o que vem depois da chamada ao método original corre depois do ataque.
3. O `DEBUG` só num combate. Com o `registo_em_debug` do guia, em [Um gestor de contexto arruma no fim](06-iteracao-e-geradores.md#um-gestor-de-contexto-arruma-no-fim), faz o primeiro combate da demonstração do `ginasio.py` mostrar cinco linhas de `DEBUG`, e o segundo nenhuma. Copia a função para o `ginasio.py`. Pista: decide que linhas da demonstração ficam dentro do bloco do `with`, e onde tem de estar a função para elas a encontrarem.

## Antes de terminares

- [ ] O `python3 -m pytest` dá `25 passed`.
- [ ] O `python3 ginasio.py` mostra os mesmos combates do início e acaba em `Ash continua com 2 Pokémon; Misty continua com 1.`
- [ ] O treinador percorre-se com `for`, e o `turnos` é um gerador que para no KO.
- [ ] O `atacar` tem o decorador `registar_ataque`, e as linhas de `DEBUG` aparecem quando o nível é `DEBUG`.
- [ ] Apagaste o `combate.py`, e a pasta tem só os seis ficheiros do ginásio, além das pastas que o Python e o pytest criam sozinhos.

![Rodapé](../../imagens/rodape.png)
