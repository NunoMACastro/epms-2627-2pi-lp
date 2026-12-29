![Cabeçalho](../../imagens/cabecalho.png)

# Laboratório: Python idiomático e contratos simples

## O que vais construir

Vais reescrever o ginásio Pokémon do tema 05 de forma mais curta e com anotações de tipo, sem mudar o que ele faz. Os 22 testes passam no início e depois de cada mudança, e a demonstração do ginásio escreve no fim exatamente o que escrevia no início. Só mudam o `ginasio.py` e o `pokemon.py`, e a pasta acaba com os mesmos seis ficheiros:

```text
ginasio-idiomatico/
├── anunciadores.py
├── erros.py
├── ginasio.py
├── pokemon.py
├── test_ginasio.py
└── test_pokemon.py
```

1. [Fase 1: Uma list comprehension constrói uma lista](#fase-1-uma-list-comprehension-constrói-uma-lista)
2. [Fase 2: O operador condicional escolhe um de dois valores](#fase-2-o-operador-condicional-escolhe-um-de-dois-valores)
3. [Fase 3: O valor de verdade: o que conta como falso](#fase-3-o-valor-de-verdade-o-que-conta-como-falso)
4. [Fase 4: Uma lambda é uma função numa só expressão](#fase-4-uma-lambda-é-uma-função-numa-só-expressão)
5. [Fase 5: As anotações de tipo dizem o que entra e o que sai](#fase-5-as-anotações-de-tipo-dizem-o-que-entra-e-o-que-sai)
6. [Fase 6: Uma anotação não é uma validação](#fase-6-uma-anotação-não-é-uma-validação)
7. [Fase 7: Anotações com listas e com None](#fase-7-anotações-com-listas-e-com-none)

## O que precisas

- O Python 3.9 ou mais recente: `python3 --version` mostra a versão. No Windows, onde o `python3` pode não existir, usa `py` em todos os comandos.
- O VS Code, para editar os ficheiros e para o terminal.
- O pytest: `python3 -m pytest --version` tem de mostrar uma versão. Se aparecer `No module named pytest`, instala-o como no passo 4 de [Preparar o projeto](../laboratorios/05-testes-com-pytest-laboratorio.md#preparar-o-projeto), no laboratório do tema 05.
- Os seis ficheiros da [pasta 05 dos exemplos](../../exemplos/python-avancado/pokemon/05-testes-com-pytest/), que copias na preparação.

## Preparar o projeto

1. Cria uma pasta nova, `ginasio-idiomatico`, fora da pasta do repositório dos alunos. Abre-a no VS Code e abre lá um terminal: o `pwd` mostra um caminho que acaba em `ginasio-idiomatico`.

2. Copia para a pasta os seis ficheiros da pasta 05 dos exemplos: o [`pokemon.py`](../../exemplos/python-avancado/pokemon/05-testes-com-pytest/pokemon.py), o [`erros.py`](../../exemplos/python-avancado/pokemon/05-testes-com-pytest/erros.py), o [`anunciadores.py`](../../exemplos/python-avancado/pokemon/05-testes-com-pytest/anunciadores.py), o [`ginasio.py`](../../exemplos/python-avancado/pokemon/05-testes-com-pytest/ginasio.py), o [`test_pokemon.py`](../../exemplos/python-avancado/pokemon/05-testes-com-pytest/test_pokemon.py) e o [`test_ginasio.py`](../../exemplos/python-avancado/pokemon/05-testes-com-pytest/test_ginasio.py). Usa estes, e não os testes que escreveste no tema 05: são os 22 testes destes ficheiros que fazem de rede neste laboratório.

3. Corre os testes antes de mexeres em qualquer coisa:

   ```bash
   python3 -m pytest
   ```

   A saída, da linha `collected` em diante, deve ser esta:

   ```text
   collected 22 items

   test_ginasio.py .......                                                  [ 31%]
   test_pokemon.py ...............                                          [100%]

   ============================== 22 passed in 0.02s ==============================
   ```

   Os 22 testes passam: é o ponto de partida. O tempo da última linha varia de uma execução para a outra, e as linhas de cima, antes da `collected`, dependem do teu computador. Se aparecer outra coisa, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

4. Corre a demonstração do ginásio:

   ```bash
   python3 ginasio.py
   ```

   O que deves ver:

   ```text
   [INFO] __main__: Combate em Cerulean: Ash com Charmander contra Misty com Starmie.

   === Ash desafia Misty no ginásio de Cerulean ===
   Charmander ataca Starmie e tira 40 de vida.
   Starmie tem 80/150 de vida.
   É super eficaz!
   Starmie ataca Charmander e tira 70 de vida.
   Charmander tem 20/150 de vida.
   Charmander ataca Starmie e tira 40 de vida.
   Starmie tem 40/150 de vida.
   É super eficaz!
   Starmie ataca Charmander e tira 70 de vida.
   Charmander está KO (0/150).
   [INFO] __main__: Fim do combate em Cerulean: venceu Misty.
   [INFO] __main__: Combate em Cerulean: Ash com Bulbasaur contra Misty com Starmie.

   === Ash desafia Misty no ginásio de Cerulean ===
   É super eficaz!
   Bulbasaur ataca Starmie e tira 50 de vida.
   Starmie está KO (0/150).
   [INFO] __main__: Fim do combate em Cerulean: venceu Ash.
   [WARNING] __main__: Combate recusado em Cerulean: Ash contra Misty, sem Pokémon com vida.

   Recusado: Não há combate em Cerulean: um dos treinadores não tem Pokémon com vida.

   Histórico do ginásio de Cerulean:
    - Ash com Charmander: venceu Misty
    - Ash com Bulbasaur: venceu Ash

   Ash continua com 2 Pokémon; Misty continua com 1.
   ```

   No fim do laboratório, a demonstração tem de escrever exatamente estas linhas. Os testes confirmam as regras, e a demonstração mostra um caso que eles não cobrem: o treinador que volta a escolher depois de um Pokémon ficar KO.

## Fase 1: Uma list comprehension constrói uma lista

Juntas ao `Treinador` o método `pokemons_com_vida`, primeiro com um ciclo e depois numa só linha, e confirmas que as duas versões dão o mesmo. Rever: [Uma list comprehension constrói uma lista](02-python-idiomatico-e-contratos.md#uma-list-comprehension-constrói-uma-lista).

1. O `escolher_pokemon` do `Treinador` e o do `Lider` procuram, cada um com o seu ciclo, os Pokémon que ainda têm vida. Um só método, que faça essa lista, serve os dois. No `ginasio.py`, na classe `Treinador`, entre o método `capturar` e o `escolher_pokemon`, acrescenta este método, com uma linha em branco antes e outra depois:

   ```python
       def pokemons_com_vida(self):
           """Devolve uma lista nova com os Pokémon da equipa que ainda podem lutar."""
           com_vida = []
           for pokemon in self.equipa:
               if pokemon.vida > 0:
                   com_vida.append(pokemon)
           return com_vida
   ```

   O `def` fica com quatro espaços, alinhado com o `def capturar`, para o método pertencer à classe.

2. Para veres o que o método devolve, precisas de um programa que o chame. Cria, na mesma pasta, o ficheiro `experiencias.py`, onde vais juntar as experiências deste laboratório. No fim, apaga-lo, e a pasta fica só com os seis ficheiros do ginásio.

   ```python
   # experiencias.py: as experiências deste laboratório. Apaga-o no fim.
   from ginasio import Treinador
   from pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

   ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 0, 40), PokemonPlanta("Bulbasaur", 110, 25, 20), PokemonAgua("Squirtle", 100, 30)])
   com_vida = ash.pokemons_com_vida()
   print(len(com_vida), "Pokémon com vida")
   for pokemon in com_vida:
       print("-", pokemon.nome)
   ```

   O Charmander do Ash começa com 0 de vida. Antes de correres, prevê quantos Pokémon tem a lista. Depois, corre:

   ```bash
   python3 experiencias.py
   ```

   O que deves ver:

   ```text
   2 Pokémon com vida
   - Bulbasaur
   - Squirtle
   ```

   O Charmander, que está KO, ficou de fora. Se aparecer `AttributeError`, vê [`'Treinador' object has no attribute 'pokemons_com_vida'`](#attributeerror-treinador-object-has-no-attribute-pokemons_com_vida).

3. Agora, a mesma lista numa só linha. No `pokemons_com_vida`, substitui as cinco linhas que estão por baixo da docstring, do `com_vida = []` ao `return com_vida`, por estas três:

   ```python
           # A list comprehension faz numa linha o que o ciclo com append fazia:
           # um Pokémon por cada um da equipa, só se tiver vida.
           return [pokemon for pokemon in self.equipa if pokemon.vida > 0]
   ```

   Corre outra vez `python3 experiencias.py`. O que deves ver: as mesmas três linhas do passo anterior. A list comprehension faz o mesmo que o ciclo.

4. Corre os testes, como depois de qualquer mudança:

   ```bash
   python3 -m pytest
   ```

   O que deves ver: a última linha diz `22 passed`. Nenhum teste chama ainda o `pokemons_com_vida`. O que os 22 confirmam é que o método novo não estragou nada do que já funcionava.

### Paragem 1

O `Treinador` tem o método `pokemons_com_vida`, com uma só linha de código, e os 22 testes passam. O `experiencias.py` mostra os dois Pokémon com vida do Ash.

## Fase 2: O operador condicional escolhe um de dois valores

Reescreves o `escolher_pokemon` do `Treinador` com o `pokemons_com_vida` e com o operador condicional, que escolhe entre o primeiro Pokémon com vida e o `None`. Rever: [O operador condicional escolhe um de dois valores](02-python-idiomatico-e-contratos.md#o-operador-condicional-escolhe-um-de-dois-valores).

1. No `ginasio.py`, no `escolher_pokemon` do `Treinador`, substitui as quatro linhas por baixo da docstring, do `for` ao `return None`, por estas:

   ```python
           com_vida = self.pokemons_com_vida()
           # O operador condicional escolhe o primeiro com vida, se houver, ou None.
           return com_vida[0] if len(com_vida) > 0 else None
   ```

   O `escolher_pokemon` do `Lider` fica como está, por agora.

2. No fim do `experiencias.py`, acrescenta três linhas, com o Ash e com um treinador novo, o Brock, que ainda não tem Pokémon:

   ```python
   print("O Ash escolhe:", ash.escolher_pokemon().nome)
   brock = Treinador("Brock")
   print("O Brock escolhe:", brock.escolher_pokemon())
   ```

   Antes de correres `python3 experiencias.py`, prevê o que escreve a última linha. O que deves ver:

   ```text
   2 Pokémon com vida
   - Bulbasaur
   - Squirtle
   O Ash escolhe: Bulbasaur
   O Brock escolhe: None
   ```

   O Ash escolhe o Bulbasaur, o primeiro com vida. A lista do Brock está vazia, a condição dá `False`, e o resultado é o `None` da direita. O `com_vida[0]`, que daria `IndexError`, não chega a ser calculado.

3. Corre `python3 -m pytest`. O que deves ver: `22 passed`. Três testes do `test_ginasio.py` usam o `escolher_pokemon` do `Treinador`: o do combate recusado, com a equipa vazia do Ash, e os dois dos combates ganhos.

4. Provoca um erro de propósito, para veres que o `else` é obrigatório. Na última linha do `escolher_pokemon` do `Treinador`, apaga o ` else None` do fim, guarda e corre `python3 experiencias.py`. O que deves ver:

   ```text
   Traceback (most recent call last):
     File ".../ginasio-idiomatico/experiencias.py", line 2, in <module>
       from ginasio import Treinador
     File ".../ginasio-idiomatico/ginasio.py", line 94
       return com_vida[0] if len(com_vida) > 0
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   SyntaxError: expected 'else' after 'if' expression
   ```

   No lugar das reticências aparece o caminho da tua pasta. O erro rebenta no `import` do `ginasio`, porque o Python lê o ficheiro todo antes de correr qualquer linha, e recusa-o. A mensagem diz que falta o `else` depois do `if`. No Python 3.9, a mensagem é só `SyntaxError: invalid syntax`, com o sinal `^` no fim da linha. Volta a escrever o ` else None`, guarda e corre outra vez `python3 -m pytest`: `22 passed`.

### Paragem 2

O `escolher_pokemon` do `Treinador` usa o `pokemons_com_vida` e o operador condicional, e os 22 testes passam.

## Fase 3: O valor de verdade: o que conta como falso

Trocas a condição `len(com_vida) > 0` pela própria lista, porque uma lista vazia conta como falso e uma com elementos conta como verdadeiro. Rever: [O valor de verdade: o que conta como falso](02-python-idiomatico-e-contratos.md#o-valor-de-verdade-o-que-conta-como-falso).

1. No fim do `experiencias.py`, acrescenta uma linha que mostra o valor de verdade das listas do Ash e do Brock:

   ```python
   print(bool(com_vida), bool(brock.pokemons_com_vida()))
   ```

   Corre `python3 experiencias.py`. A última linha que deves ver é `True False`: a lista do Ash, com dois Pokémon, conta como verdadeira, e a do Brock, vazia, como falsa.

2. No `escolher_pokemon` do `Treinador`, substitui as duas últimas linhas, o comentário e o `return`, por estas:

   ```python
           # Uma lista vazia conta como falso: sem Pokémon com vida, devolve None.
           return com_vida[0] if com_vida else None
   ```

   A condição passa a ser a própria lista, e lê-se "se há Pokémon com vida".

3. Corre `python3 experiencias.py` e `python3 -m pytest`. O que deves ver: as mesmas linhas do passo 1, a acabar em `True False`, e `22 passed`.

### Paragem 3

Os dois métodos do `Treinador` que mudaste estão assim:

```python
    def pokemons_com_vida(self):
        """Devolve uma lista nova com os Pokémon da equipa que ainda podem lutar."""
        # A list comprehension faz numa linha o que o ciclo com append fazia:
        # um Pokémon por cada um da equipa, só se tiver vida.
        return [pokemon for pokemon in self.equipa if pokemon.vida > 0]

    def escolher_pokemon(self):
        """Devolve o primeiro Pokémon da equipa que ainda pode lutar, ou None."""
        com_vida = self.pokemons_com_vida()
        # Uma lista vazia conta como falso: sem Pokémon com vida, devolve None.
        return com_vida[0] if com_vida else None
```

O `pokemons_com_vida` faz a lista, e o `escolher_pokemon` só decide entre o primeiro dela e o `None`. Os 22 testes passam.

## Fase 4: Uma lambda é uma função numa só expressão

Reescreves o `escolher_pokemon` do `Lider` com o `max`, que recebe uma lambda como chave para saber pelo que compara os Pokémon. Rever: [Uma lambda é uma função numa só expressão](02-python-idiomatico-e-contratos.md#uma-lambda-é-uma-função-numa-só-expressão).

1. Antes de mudares o `Lider`, experimenta o `max` com os Pokémon do Ash. No fim do `experiencias.py`, acrescenta:

   ```python
   print(max(ash.equipa).nome)
   ```

   Corre `python3 experiencias.py`. Depois das linhas que já conheces, o que deves ver:

   ```text
   Traceback (most recent call last):
     File ".../ginasio-idiomatico/experiencias.py", line 14, in <module>
       print(max(ash.equipa).nome)
             ~~~^^^^^^^^^^^^
   TypeError: '>' not supported between instances of 'PokemonPlanta' and 'PokemonFogo'
   ```

   O `max` compara os elementos com `>`, e o `>` não sabe comparar uma `PokemonPlanta` com um `PokemonFogo`: não há uma regra que diga qual dos dois é maior. No Python 3.9, a linha dos sinais `~` e `^` não aparece.

2. A chave diz ao `max` o valor pelo qual compara, e dá-se com uma lambda. Uma lambda escreve-se com a palavra `lambda`, o parâmetro, dois pontos e a expressão que a função devolve. Por exemplo, `lambda pokemon: pokemon.vida` recebe um Pokémon e devolve a vida dele. Substitui essa última linha do `experiencias.py` por esta:

   ```python
   print("Com mais vida no Ash:", max(ash.equipa, key=lambda pokemon: pokemon.vida).nome)
   ```

   O Charmander tem 0 de vida, o Bulbasaur 110 e o Squirtle 100. Antes de correres, prevê o nome que aparece. A última linha que deves ver é `Com mais vida no Ash: Bulbasaur`. O `max` chamou a lambda com cada Pokémon, comparou as vidas e devolveu o Pokémon da maior.

3. Agora, o `Lider`. No `ginasio.py`, no `escolher_pokemon` do `Lider`, substitui as seis linhas por baixo da docstring, do `escolhido = None` ao `return escolhido`, por estas:

   ```python
           com_vida = self.pokemons_com_vida()
           # O max compara os Pokémon pelo que a lambda devolve, a vida. Numa lista
           # vazia, o max dá erro: por isso o operador condicional vem primeiro.
           return max(com_vida, key=lambda pokemon: pokemon.vida) if com_vida else None
   ```

   O `Lider` herda o `pokemons_com_vida` do `Treinador`. O `if com_vida else None` é a guarda do caso vazio, com o operador condicional e o valor de verdade das fases 2 e 3.

4. Corre `python3 -m pytest`. O que deves ver: `22 passed`. Os três testes do líder, o do Pokémon com mais vida, o de todos KO e o da equipa vazia, passam com a versão nova.

5. Provoca um erro de propósito, para veres o que a guarda evita. Na última linha do `escolher_pokemon` do `Lider`, apaga o ` if com_vida else None` do fim, guarda e corre `python3 -m pytest`. A saída é longa. O fim dela é este:

   ```text
   E       ValueError: max() iterable argument is empty

   ginasio.py:105: ValueError
   =========================== short test summary info ============================
   FAILED test_ginasio.py::test_o_lider_com_todos_ko_nao_escolhe_nenhum - ValueE...
   FAILED test_ginasio.py::test_o_lider_com_a_equipa_vazia_nao_escolhe_nenhum - ...
   ========================= 2 failed, 20 passed in 0.03s =========================
   ```

   Falharam dois testes, com a mesma linha `E` em cada um: o `max` recebeu uma lista vazia e lançou um `ValueError`. No de todos KO, a equipa tem dois Pokémon, mas nenhum com vida, e a lista dos que têm vida fica vazia. No outro, a equipa não tem ninguém. No Python 3.9, a mensagem é `max() arg is an empty sequence`. Volta a escrever o ` if com_vida else None`, guarda e corre outra vez: `22 passed`. Rever: [Os casos vazios precisam de guarda](02-python-idiomatico-e-contratos.md#os-casos-vazios-precisam-de-guarda).

### Paragem 4

O `escolher_pokemon` do `Lider` tem duas linhas de código, a lista e o `max` com a guarda, e os 22 testes passam.

## Fase 5: As anotações de tipo dizem o que entra e o que sai

Anotas o tipo de cada parâmetro e do valor devolvido em todos os métodos do `pokemon.py`. Rever: [As anotações de tipo dizem o que entra e o que sai](02-python-idiomatico-e-contratos.md#as-anotações-de-tipo-dizem-o-que-entra-e-o-que-sai).

1. Na classe `Pokemon`, troca a linha de cada `def` pela linha anotada. São oito, pela ordem em que aparecem no ficheiro, e o corpo de cada método fica igual:

   - `def __init__(self, nome: str, tipo: str, vida: int, ataque: int) -> None:`
   - `def vida(self) -> int:`
   - `def vida(self, valor: int) -> None:`
   - `def ataque(self) -> int:`
   - `def ataque(self, valor: int) -> None:`
   - `def verificar_vida(self) -> bool:`
   - `def calcular_dano(self, alvo: "Pokemon") -> int:`
   - `def atacar(self, alvo: "Pokemon") -> None:`

   As duas linhas de `vida` são o get e o set. O get, por baixo do `@property`, devolve um `int`, e o set, por baixo do `@vida.setter`, recebe-o. As de `ataque` são iguais. O `"Pokemon"` vai entre aspas porque estas linhas estão dentro da própria classe `Pokemon`, que ainda não acabou de ser lida.

2. Antes de passares às classes-filhas, confirma que a classe `Pokemon` anotada corre. Prevê se a demonstração do `pokemon.py` vai escrever alguma coisa diferente. Depois, corre:

   ```bash
   python3 pokemon.py
   ```

   O que deves ver:

   ```text
   Bulbasaur: vida 150, ataque 25
   Squirtle: vida 100, ataque 50

   É super eficaz!
   Charmander ataca Bulbasaur e tira 80 de vida.
   Bulbasaur tem 70/150 de vida.
   Bulbasaur recupera vida.
   Bulbasaur tem 90/150 de vida.
   É super eficaz!
   Squirtle ataca Charmander e tira 100 de vida.
   Charmander está KO (0/150).
   Charmander está KO e não pode atacar.
   Charmander já está KO.
   ```

   É a mesma saída de antes das anotações, porque elas não mudam nada quando o programa corre. As classes-filhas ainda não têm anotações, e isso não faz diferença: num ficheiro, uns métodos podem ter anotações e outros não. Se aparecer `NameError: name 'Pokemon' is not defined`, vê [Se alguma coisa falhar](#nameerror-name-pokemon-is-not-defined).

3. Nas três classes-filhas, faz o mesmo com as sete linhas de `def`. A `PokemonFogo` e a `PokemonAgua` têm as mesmas duas linhas:

   - `def __init__(self, nome: str, vida: int, ataque: int) -> None:`
   - `def calcular_dano(self, alvo: Pokemon) -> int:`

   A `PokemonPlanta` tem o mesmo `calcular_dano`, e estas duas:

   - `def __init__(self, nome: str, vida: int, ataque: int, regeneracao: int) -> None:`
   - `def recuperar(self) -> None:`

   Aqui, a classe `Pokemon` já existe, e o tipo do `alvo` escreve-se sem aspas.

4. Corre outra vez `python3 pokemon.py` e `python3 -m pytest`. O que deves ver: as mesmas linhas do passo 2 e `22 passed`.

### Paragem 5

As quinze linhas de `def` do `pokemon.py` têm anotações. A demonstração e os 22 testes dão o mesmo que antes.

## Fase 6: Uma anotação não é uma validação

Passas ao construtor de um Pokémon valores que as anotações não pedem e vês o que o Python faz com eles. Rever: [Uma anotação não é uma validação](02-python-idiomatico-e-contratos.md#uma-anotação-não-é-uma-validação).

1. A anotação do construtor diz `vida: int`. No fim do `experiencias.py`, acrescenta um Charmander com a vida escrita por extenso:

   ```python
   charmander = PokemonFogo("Charmander", "noventa", 40)
   ```

   Corre `python3 experiencias.py`. As primeiras linhas são as do passo 2 da fase 4, e depois vem o erro:

   ```text
   Traceback (most recent call last):
     File ".../ginasio-idiomatico/experiencias.py", line 15, in <module>
       charmander = PokemonFogo("Charmander", "noventa", 40)
     File ".../ginasio-idiomatico/pokemon.py", line 99, in __init__
       super().__init__(nome, "Fogo", vida, ataque)
       ~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     File ".../ginasio-idiomatico/pokemon.py", line 30, in __init__
       self.vida = vida
       ^^^^^^^^^
     File ".../ginasio-idiomatico/pokemon.py", line 41, in vida
       if valor < VIDA_MINIMA:
          ^^^^^^^^^^^^^^^^^^^
   TypeError: '<' not supported between instances of 'str' and 'int'
   ```

   Lê o traceback de baixo para cima. O erro nasceu na linha 41 do `pokemon.py`, no set da vida, quando o `<` tentou comparar o texto `"noventa"` com o número 0. A anotação deixou o texto entrar no construtor, e o programa só parou por acaso, mais à frente.

2. Agora, um valor errado que nem esse acaso tem. Substitui a linha do `"noventa"` por estas duas:

   ```python
   charmander = PokemonFogo("Charmander", 90.5, 40)
   charmander.verificar_vida()
   ```

   Corre `python3 experiencias.py`. A última linha que deves ver é `Charmander tem 90.5/150 de vida.` A vida de 90,5 não é um `int`, e nenhuma linha deu erro.

3. Troca o `90.5` por `200` e corre outra vez. Prevê com que vida fica o Charmander. A última linha que deves ver é `Charmander tem 150/150 de vida.` Quem travou os 200 não foi a anotação, que os aceita, porque 200 é um `int`. Foi o set da vida, que é código que corre: uma validação em execução.

### Paragem 6

O `experiencias.py` mostrou que o Python não confirma as anotações: o texto parou o programa por acaso, numa comparação, e o 90,5 foi aceite sem erro. O 200 foi corrigido pelo set.

## Fase 7: Anotações com listas e com None

Anotas os métodos e as listas do `ginasio.py`, com `list[...]` para as listas e com o `Optional` para o que pode ser `None`. Rever: [Anotações com listas e com None](02-python-idiomatico-e-contratos.md#anotações-com-listas-e-com-none).

1. As anotações do `ginasio.py` usam o `Optional`, do módulo `typing`, e a classe `Pokemon`, que o ficheiro ainda não importa. No `ginasio.py`, a seguir à linha `from dataclasses import dataclass`, acrescenta:

   ```python
   from typing import Optional
   ```

   E substitui a linha `from pokemon import PokemonAgua, PokemonFogo, PokemonPlanta` por esta:

   ```python
   from pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta
   ```

   Corre `python3 -m pytest`: `22 passed`. Importar não muda nada no que o ginásio faz.

2. Na classe `Treinador`, o construtor ganha a anotação do `nome`, do retorno e da equipa. Fica assim:

   ```python
       def __init__(self, nome: str) -> None:
           """Cria um treinador com um nome e a equipa vazia."""
           self.nome = nome
           # AGREGAÇÃO: a equipa começa vazia e recebe Pokémon que já existiam.
           self.equipa: list[Pokemon] = []
   ```

   Nos outros quatro métodos do `Treinador`, troca só a linha do `def`, e o corpo fica igual:

   - `def com_equipa(cls, nome: str, pokemons: list[Pokemon]) -> "Treinador":`
   - `def capturar(self, pokemon: Pokemon) -> None:`
   - `def pokemons_com_vida(self) -> list[Pokemon]:`
   - `def escolher_pokemon(self) -> Optional[Pokemon]:`

   O `com_equipa` devolve `"Treinador"` entre aspas, porque está dentro da própria classe `Treinador`. O `escolher_pokemon` devolve um Pokémon ou `None`, e é isso que o `Optional[Pokemon]` diz. No `Lider`, a linha do `escolher_pokemon` fica igual a esta última.

3. Na classe `Combate`, a linha do `resumo` passa a `def resumo(self) -> str:`. Na classe `Ginasio`, o construtor fica assim:

   ```python
       def __init__(self, cidade: str, lider: Treinador) -> None:
           """Cria um ginásio com a cidade e o líder, e as duas listas vazias."""
           self.cidade = cidade
           self.lider = lider              # AGREGAÇÃO: Treinador criado fora
           self.desafiantes: list[Treinador] = []  # AGREGAÇÃO: existem sem o ginásio
           self.combates: list[Combate] = []       # COMPOSIÇÃO: só o ginásio os cria
   ```

   As duas linhas das listas mantêm os comentários do fim, agora com menos espaços antes do `#`. Nos outros três métodos do `Ginasio`, troca só a linha do `def`:

   - `def combater(self, desafiante: Treinador) -> None:`
   - `def mostrar_historico(self) -> None:`
   - `def anunciar_combates(self, anunciador) -> None:`

   O `anunciador` não tem anotação, porque pode ser um objeto de qualquer classe com o método `anunciar`.

4. Corre `python3 -m pytest` e `python3 ginasio.py`. O que deves ver: `22 passed`, e a demonstração com as mesmas linhas do passo 4 de [Preparar o projeto](#preparar-o-projeto). A primeira é `[INFO] __main__: Combate em Cerulean: ...`, e a última é `Ash continua com 2 Pokémon; Misty continua com 1.` Se aparecer `NameError: name 'Optional' is not defined`, vê [Se alguma coisa falhar](#nameerror-name-optional-is-not-defined).

5. As experiências acabaram: apaga o `experiencias.py`.

### Paragem 7

O `ginasio.py` está reescrito e anotado. Para o conferires, compara-o com o [`ginasio.py` da pasta 02 dos exemplos](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/ginasio.py). O código é igual, e só o texto do início do ficheiro é diferente.

O `pokemons_com_vida` é usado pelos dois `escolher_pokemon`: o do `Treinador` fica com o primeiro da lista, e o do `Lider` com o de mais vida, com o `max`. As anotações dizem, em cada `def`, o que entra e o que sai, sem mudar nada no que o código faz.

## Se alguma coisa falhar

1. Estás na pasta certa? Escreve `pwd` no terminal, ou `cd` na linha de comandos clássica do Windows, e confirma que o caminho acaba em `ginasio-idiomatico`.
2. Guardaste o ficheiro antes de correres? O Python e o pytest leem os ficheiros como estão no disco.
3. O `experiencias.py` está na mesma pasta que o `ginasio.py` e o `pokemon.py`?
4. Uma mudança partiu os testes e não sabes porquê? Compara as linhas que mudaste com as do passo onde estás, uma a uma. Mudaste uma coisa de cada vez, por isso o erro está na última mudança.
5. Faltaste a uma aula, ou queres recomeçar? Faz [Preparar o projeto](#preparar-o-projeto) e refaz as fases anteriores à tua: cada uma muda poucas linhas. Para conferir o resultado de uma fase, a [paragem 3](#paragem-3) mostra os dois métodos do `Treinador`, e a [pasta 02 dos exemplos](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/) tem os ficheiros do fim.

### `import file mismatch`

O terminal está numa pasta que tem lá dentro outros ficheiros de testes com os nomes dos teus, como os do tema 05 ou os dos exemplos. O pytest encontrou os dois e parou. Abre a `ginasio-idiomatico` no VS Code e corre o pytest num terminal aberto nela.

### `ModuleNotFoundError: No module named 'ginasio'`

O `experiencias.py` não está na mesma pasta que o `ginasio.py`, ou o terminal está noutra pasta. O Python procura o `ginasio.py` ao lado do programa que corres. Confirma a pasta, como na primeira verificação, e onde guardaste o `experiencias.py`.

### `AttributeError: 'Treinador' object has no attribute 'pokemons_com_vida'`

O Python não encontrou o método no `Treinador`. Há duas causas. O nome está escrito de outra forma no `def`, como `pokemon_com_vida`; no Python 3.14, o fim da mensagem sugere o nome parecido, com `Did you mean`. Ou o `def` não tem os quatro espaços do `def capturar`, e o método ficou fora da classe.

### `IndentationError` ou `unexpected indent`

Uma linha tem espaços a mais ou a menos, quase sempre depois de colar um bloco. As linhas do corpo de um método têm oito espaços, quatro mais do que o `def`. A mensagem diz o ficheiro e o número da linha.

### `NameError: name 'Pokemon' is not defined`

Há duas causas, conforme o ficheiro que a mensagem aponta. No `pokemon.py`, uma anotação dentro da classe `Pokemon` ficou sem as aspas: escreve `"Pokemon"`. No `ginasio.py`, falta o `Pokemon` na linha `from pokemon import`, do passo 1 da fase 7. No Python 3.14, estes dois esquecimentos não dão erro, porque essa versão só lê as anotações quando alguém lhas pede. Corrige-os na mesma, para o ficheiro correr nas outras versões.

### `NameError: name 'Optional' is not defined`

Falta a linha `from typing import Optional` no início do `ginasio.py`. Com o pytest, aparece `ERROR collecting test_ginasio.py`, e o pytest para sem correr nenhum teste. Acrescenta a linha, como no passo 1 da fase 7. No Python 3.14, o esquecimento não dá erro, pela mesma razão do anterior.

### `TypeError: 'type' object is not subscriptable`

Estás a usar o Python 3.8 ou mais antigo, que não aceita `list[Pokemon]`. Confirma com `python3 --version`. O laboratório precisa do Python 3.9 ou mais recente: fala com o professor, para saberes que Python usar nesse computador.

### Os testes passam, e a demonstração escreve outra coisa

Os testes não cobrem todos os casos. Compara a saída de `python3 ginasio.py` com a do passo 4 de [Preparar o projeto](#preparar-o-projeto), para encontrares a primeira linha diferente. Uma diferença no segundo combate aponta para o `escolher_pokemon` do `Treinador`: confirma que ele usa o `pokemons_com_vida`, e não a equipa inteira.

## Desafios

Copia a pasta `ginasio-idiomatico` inteira para uma pasta nova, `ginasio-idiomatico-desafios`, e abre essa no VS Code. Se a cópia trouxer uma pasta `__pycache__`, apaga-a, porque guarda os caminhos da pasta antiga. A `ginasio-idiomatico` fica como no fim da fase 7.

1. Tapar um buraco na rede. Um colega propõe esta versão do `escolher_pokemon` do `Treinador`, mais curta do que a tua:

   ```python
       def escolher_pokemon(self) -> Optional[Pokemon]:
           """Devolve o primeiro Pokémon da equipa que ainda pode lutar, ou None."""
           return self.equipa[0] if self.equipa else None
   ```

   Com ela, os 22 testes passam, mas a demonstração do ginásio muda. Outro colega propõe uma terceira versão, que usa o `pokemons_com_vida` mas devolve o último da lista, com `return com_vida[-1] if com_vida else None`. Escreve, no `test_ginasio.py`, um teste que falhe com as duas versões dos colegas e passe com a tua. Confirma as três coisas, trocando de versão, e no fim deixa a tua.

   Pista: em que equipa é que a versão do colega e a tua escolhem Pokémon diferentes? Olha para o estado do primeiro Pokémon da equipa.

2. A vida total da equipa. Acrescenta ao `Treinador` um método `vida_total`, com anotações e docstring, que devolve a soma das vidas dos Pokémon da equipa. Escreve dois testes: um treinador com o Charmander com 90 de vida e o Bulbasaur com 110 tem 200; um treinador acabado de criar tem 0. Decide se o método precisa de uma guarda para o caso vazio, e escreve a razão num comentário, por cima do `return`.

   Pista: lembra-te do que o `sum` faz com uma lista vazia, e compara com o `max`.

3. Anotar os anunciadores. Anota os métodos do `anunciadores.py`: o construtor do `Placard` e os dois `anunciar`. O `combate` que cada `anunciar` recebe é um objeto `Combate`, do `ginasio.py`. No fim, os testes continuam a passar, e `python3 anunciadores.py` corre sem erro e sem escrever nada.

   Pista: para usares o nome `Combate` numa anotação, o ficheiro tem de o conhecer. Pensa no que falta no início do `anunciadores.py`.

## Antes de terminares

- [ ] A pasta `ginasio-idiomatico` tem só os seis ficheiros do ginásio, além das pastas que o Python e o pytest criam sozinhos.
- [ ] `python3 -m pytest` diz `22 passed`.
- [ ] `python3 ginasio.py` escreve exatamente as linhas do passo 4 de [Preparar o projeto](#preparar-o-projeto).
- [ ] O código do teu `ginasio.py` e do teu `pokemon.py` está igual ao da [pasta 02 dos exemplos](../../exemplos/python-avancado/pokemon/02-python-idiomatico-e-contratos/). Só o texto do início de cada ficheiro é diferente.

![Rodapé](../../imagens/rodape.png)
