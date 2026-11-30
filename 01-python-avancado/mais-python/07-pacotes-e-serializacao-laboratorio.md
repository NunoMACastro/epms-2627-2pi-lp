![Cabeçalho](../../imagens/cabecalho.png)

# Laboratório: Pacotes, serialização e distribuição

## O que vais construir

Vais transformar o ginásio da versão 06 num projeto com o pacote `pokedex`. O pacote guarda a equipa em JSON, tem um menu e uma janela, e instala-se com o comando `pokedex-menu`. No fim, a pasta tem estes ficheiros, além das pastas que o Python e o `pip` criam:

```text
ginasio-em-pacote/
├── pokedex/
│   ├── __init__.py
│   ├── __main__.py
│   ├── anunciadores.py
│   ├── erros.py
│   ├── ginasio.py
│   ├── janela.py
│   ├── menu.py
│   ├── persistencia.py
│   └── pokemon.py
├── testes/
│   ├── test_ginasio.py
│   ├── test_persistencia.py
│   └── test_pokemon.py
└── pyproject.toml
```

A janela mostra a equipa numa lista, os campos da captura, três botões e uma linha de mensagens.

1. [Fase 1: Um ambiente virtual isola as dependências](#fase-1-um-ambiente-virtual-isola-as-dependências)
2. [Fase 2: Um pacote é uma pasta com um `__init__.py`](#fase-2-um-pacote-é-uma-pasta-com-um-__init__py)
3. [Fase 3: Dentro do pacote, os imports levam um ponto](#fase-3-dentro-do-pacote-os-imports-levam-um-ponto)
4. [Fase 4: O `__init__.py` junta as classes principais](#fase-4-o-__init__py-junta-as-classes-principais)
5. [Fase 5: O `__main__.py` é o programa do pacote](#fase-5-o-__main__py-é-o-programa-do-pacote)
6. [Fase 6: Os testes ficam numa pasta à parte](#fase-6-os-testes-ficam-numa-pasta-à-parte)
7. [Fase 7: Serializar é escrever um objeto como texto](#fase-7-serializar-é-escrever-um-objeto-como-texto)
8. [Fase 8: Um caminho é um objeto `Path`](#fase-8-um-caminho-é-um-objeto-path)
9. [Fase 9: Desserializar é reconstruir e verificar](#fase-9-desserializar-é-reconstruir-e-verificar)
10. [Fase 10: Testar a ida e volta numa pasta temporária](#fase-10-testar-a-ida-e-volta-numa-pasta-temporária)
11. [Fase 11: O menu só pergunta e mostra](#fase-11-o-menu-só-pergunta-e-mostra)
12. [Fase 12: Uma janela é feita de elementos](#fase-12-uma-janela-é-feita-de-elementos)
13. [Fase 13: Um botão recebe o método, sem parênteses](#fase-13-um-botão-recebe-o-método-sem-parênteses)
14. [Fase 14: A janela só mostra o que o domínio decide](#fase-14-a-janela-só-mostra-o-que-o-domínio-decide)
15. [Fase 15: O `pyproject.toml` é a ficha do pacote](#fase-15-o-pyprojecttoml-é-a-ficha-do-pacote)
16. [Fase 16: Um ponto de entrada é um comando](#fase-16-um-ponto-de-entrada-é-um-comando)

## O que precisas

- O Python, a partir do 3.9: o `python3 --version` mostra `Python 3.9.6` ou mais recente. No Windows, escreve `py` no lugar de `python3`, até ativares o ambiente da fase 1.
- O tkinter, que vem com o Python: o `python3 -c "import tkinter; print(tkinter.TkVersion)"` escreve um número, como `8.6`.
- O VS Code.
- A internet, para o `pip` descarregar o que instala.
- Os seis ficheiros da [pasta 06 dos exemplos](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/), que copias na preparação.

## Preparar o projeto

1. Cria uma pasta nova, `ginasio-em-pacote`, onde guardas os trabalhos da disciplina, fora da pasta do repositório dos alunos. No VS Code, escolhe `Open Folder...` no menu File e abre essa pasta. Depois, no menu Terminal, escolhe New Terminal e escreve `pwd`. O que deves ver: o caminho da tua pasta, a acabar em `ginasio-em-pacote`.

2. Copia para a pasta os seis ficheiros da pasta 06 dos exemplos: o [`pokemon.py`](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/pokemon.py), o [`erros.py`](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/erros.py), o [`anunciadores.py`](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/anunciadores.py), o [`ginasio.py`](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/ginasio.py), o [`test_pokemon.py`](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/test_pokemon.py) e o [`test_ginasio.py`](../../exemplos/python-avancado/pokemon/06-iteracao-e-geradores/test_ginasio.py). Em cada um: abre-o, copia o conteúdo, cria no painel Explorer um ficheiro com o mesmo nome, cola e guarda.

3. Confirma o ponto de partida com a demonstração do ginásio:

   ```bash
   python3 ginasio.py
   ```

   O que deves ver: os combates, o histórico e as linhas do registo, que começam por `[INFO] __main__` ou `[WARNING] __main__`. A última linha é `Ash continua com 2 Pokémon; Misty continua com 1.` Se aparecer outra coisa, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

## Fase 1: Um ambiente virtual isola as dependências

Crias um ambiente virtual na pasta do projeto e instalas lá o pytest, só para este projeto. Rever: [Um ambiente virtual isola as dependências](07-pacotes-e-serializacao.md#um-ambiente-virtual-isola-as-dependências).

1. Cria o ambiente, com o terminal na pasta do projeto:

   ```bash
   python3 -m venv .venv
   ```

   No Windows, o comando é `py -m venv .venv`.

   O que deves ver: o terminal não escreve nada, e aparece uma pasta nova, `.venv`, no painel Explorer. Se o VS Code mostrar a pergunta "We noticed a new environment has been created. Do you want to select it for the workspace folder?", carrega em Yes.

2. Ativa o ambiente. Em macOS e em Linux, o comando é este:

   ```bash
   source .venv/bin/activate
   ```

   No Windows, no PowerShell, que é o terminal que o VS Code abre, o comando é `.venv\Scripts\Activate.ps1`. Na linha de comandos clássica do Windows, é `.venv\Scripts\activate.bat`.

   O que deves ver: o início da linha do terminal passa a mostrar `(.venv)`. Daqui em diante, com o ambiente ativo, o comando é `python`, sem o 3, em todos os sistemas. Se o PowerShell recusar o comando, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

3. Corre os testes da versão 06:

   ```bash
   python -m pytest
   ```

   O que deves ver: `No module named pytest`, depois do caminho do Python do ambiente, a acabar em `.venv`. Mesmo que tenhas instalado o pytest no tema 05, ele ficou no Python do computador, e o ambiente não o vê.

4. Instala o pytest no ambiente. O `pip` descarrega-o da internet e junta-o só ao Python do ambiente:

   ```bash
   python -m pip install pytest
   ```

   O que deves ver: várias linhas `Collecting` e `Downloading`, e perto do fim `Successfully installed`, com o pytest e as bibliotecas de que ele precisa. Pode aparecer ainda um aviso a dizer que há uma versão nova do `pip`, que não é um erro.

5. Corre outra vez os testes:

   ```bash
   python -m pytest
   ```

   O que deves ver, a partir da linha `collected`:

   ```text
   collected 25 items

   test_ginasio.py ..........                                               [ 40%]
   test_pokemon.py ...............                                          [100%]

   ============================== 25 passed in 0.03s ==============================
   ```

   O tempo do fim muda de vez para vez. Se aparecer outra coisa, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

### Paragem 1

O terminal mostra `(.venv)` no início da linha, e `python -m pytest` diz `25 passed`. Num terminal novo, confirma sempre o `(.venv)`; se não estiver lá, ativa outra vez o ambiente, com o comando do passo 2.

Pensa antes de continuares: porque é que a pasta `.venv` não se entrega ao professor nem se guarda no Git? A resposta: tem os caminhos do teu computador e não serviria noutro, e refaz-se em qualquer computador com os comandos dos passos 1, 2 e 4.

## Fase 2: Um pacote é uma pasta com um `__init__.py`

Crias a pasta do pacote e mudas para lá o primeiro módulo, o `pokemon.py`, que não importa nenhum outro ficheiro do ginásio. Rever: [Um pacote é uma pasta com um `__init__.py`](07-pacotes-e-serializacao.md#um-pacote-é-uma-pasta-com-um-__init__py).

1. Cria a pasta do pacote. No painel Explorer, com o rato na zona da pasta do projeto, carrega no ícone de pasta nova (New Folder) e escreve `pokedex`. Dentro dela, cria o ficheiro `__init__.py`, com dois traços antes e dois depois, com esta primeira versão:

   ```python
   """O pacote pokedex: o ginásio Pokémon das aulas de Python avançado, num pacote.

   Uma pasta com um __init__.py é um pacote: os ficheiros dela importam-se como
   pokedex.ginasio ou pokedex.pokemon.
   """
   ```

2. Arrasta o `pokemon.py`, no painel Explorer, para dentro da pasta `pokedex`. Se o VS Code perguntar se tens a certeza, carrega em Move. Se perguntar se atualiza os imports, responde que não: mudas tu, para veres o erro.

3. Corre outra vez a demonstração:

   ```bash
   python ginasio.py
   ```

   O que deves ver, no fim:

   ```text
   ModuleNotFoundError: No module named 'pokemon'
   ```

   A linha de cima é a 54 do `ginasio.py`, a do `from pokemon import`. O `pokemon.py` já não está ao lado do `ginasio.py`: agora é o módulo `pokedex.pokemon`.

4. No `ginasio.py`, substitui a linha `from pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta` por esta, com o nome composto:

   ```python
   from pokedex.pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta
   ```

   Corre outra vez `python ginasio.py`. O que deves ver: a demonstração inteira, com a última linha de sempre.

5. Corre os testes com `python -m pytest`. O que deves ver, no fim:

   ```text
   ERROR test_ginasio.py
   ERROR test_pokemon.py
   !!!!!!!!!!!!!!!!!!! Interrupted: 2 errors during collection !!!!!!!!!!!!!!!!!!!!
   ```

   Os dois ficheiros de testes param ao recolher, `collection`, e mais acima cada erro diz `ModuleNotFoundError: No module named 'pokemon'`. Também eles importam o `pokemon.py` pelo nome antigo.

6. No `test_pokemon.py` e no `test_ginasio.py`, substitui a linha que começa por `from pokemon import` pela mesma linha com `from pokedex.pokemon import`. No `test_pokemon.py` fica `from pokedex.pokemon import PokemonAgua, PokemonFogo, PokemonPlanta`. No `test_ginasio.py` fica `from pokedex.pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta`. Corre `python -m pytest`. O que deves ver: `25 passed`.

### Paragem 2

A pasta `pokedex` tem o `__init__.py` e o `pokemon.py`. O `python ginasio.py` corre a demonstração, e `python -m pytest` diz `25 passed`.

Pensa antes de continuares: porque é que o `ginasio.py`, ainda na pasta do projeto, encontra o `pokedex.pokemon`? A resposta: com `python ginasio.py`, o Python procura os módulos na pasta do ficheiro que corre, e a pasta `pokedex` está lá, ao lado dele.

## Fase 3: Dentro do pacote, os imports levam um ponto

Mudas para o pacote os outros três módulos do ginásio, e o `ginasio.py` passa a importar os vizinhos com um ponto. Rever: [Dentro do pacote, os imports levam um ponto](07-pacotes-e-serializacao.md#dentro-do-pacote-os-imports-levam-um-ponto).

1. Arrasta o `erros.py`, o `anunciadores.py` e o `ginasio.py` para dentro da pasta `pokedex`. Na pasta do projeto ficam só os dois ficheiros de testes, a pasta `.venv` e a pasta `pokedex`.

2. Corre a demonstração, que agora é um módulo do pacote:

   ```bash
   python -m pokedex.ginasio
   ```

   O que deves ver, no fim:

   ```text
   ModuleNotFoundError: No module named 'erros'
   ```

   A linha de cima é a 53 do `pokedex/ginasio.py`, a do `from erros import`. O Python procura um módulo `erros` fora do pacote, na pasta do terminal, e ele já lá não está.

3. No `pokedex/ginasio.py`, substitui as duas linhas dos imports do ginásio, a do `from erros` e a do `from pokedex.pokemon`, por estas três:

   ```python
   # Dentro do pacote, o ponto quer dizer "deste pacote": .erros é o pokedex/erros.py.
   from .erros import EquipaCheia, SemPokemonComVida
   from .pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta
   ```

4. Corre outra vez `python -m pokedex.ginasio`. O que deves ver: a demonstração inteira, com as linhas do registo a começar por `[INFO] __main__` ou `[WARNING] __main__`, e a última linha de sempre.

5. Vê agora o que acontece se correres o ficheiro pelo caminho, como se fazia antes do pacote:

   ```bash
   python pokedex/ginasio.py
   ```

   O que deves ver, no fim:

   ```text
   ImportError: attempted relative import with no known parent package
   ```

   A mensagem quer dizer "import relativo sem um pacote conhecido". Corrido pelo caminho, o ficheiro não sabe que é do pacote `pokedex`, e o ponto do `.erros` não aponta para nada. Com o `-m` e o nome composto, o Python sabe de que pacote é o módulo.

6. Os testes ainda importam do ginásio pelo nome antigo. No `test_ginasio.py`, substitui as linhas `from erros import EquipaCheia, SemPokemonComVida` e `from ginasio import Combate, Ginasio, Lider, Treinador` por estas duas:

   ```python
   from pokedex.erros import EquipaCheia, SemPokemonComVida
   from pokedex.ginasio import Combate, Ginasio, Lider, Treinador
   ```

   Os testes estão fora do pacote, e por isso usam o nome composto, e não o ponto. Corre `python -m pytest`. O que deves ver: `25 passed`.

### Paragem 3

A pasta do projeto está assim, sem contar com a `.venv`:

```text
ginasio-em-pacote/
├── pokedex/
│   ├── __init__.py
│   ├── anunciadores.py
│   ├── erros.py
│   ├── ginasio.py
│   └── pokemon.py
├── test_ginasio.py
└── test_pokemon.py
```

O `python -m pokedex.ginasio` corre a demonstração, e `python -m pytest` diz `25 passed`.

Pensa antes de continuares: o `anunciadores.py` precisou de alguma mudança? A resposta: não. Não importa nenhum outro módulo do ginásio: o `Ginasio` usa os anunciadores por duck typing, sem os importar.

## Fase 4: O `__init__.py` junta as classes principais

O `__init__.py` passa a importar as classes principais, para quem usa o pacote as encontrar no nome dele. Rever: [O `__init__.py` junta as classes principais](07-pacotes-e-serializacao.md#o-__init__py-junta-as-classes-principais).

1. Experimenta importar o `Treinador` do pacote. O `-c` passa ao Python uma linha de código, entre aspas:

   ```bash
   python -c "from pokedex import Treinador"
   ```

   O que deves ver, no fim:

   ```text
   ImportError: cannot import name 'Treinador' from 'pokedex' (/Users/.../ginasio-em-pacote/pokedex/__init__.py)
   ```

   O nome `pokedex` é o `__init__.py`, e ele ainda só tem a docstring. O `Treinador` está no `pokedex/ginasio.py`.

2. Substitui o `pokedex/__init__.py` inteiro por esta versão, com a docstring mais completa e três linhas de imports:

   ```python
   """O pacote pokedex: o ginásio Pokémon das aulas de Python avançado, num pacote.

   Uma pasta com um __init__.py é um pacote: os ficheiros dela importam-se como
   pokedex.ginasio ou pokedex.pokemon. Este ficheiro corre na primeira vez que
   alguém importa o pacote, e junta aqui as classes principais, para quem usa o
   pacote as importar sem saber em que ficheiro estão:

       from pokedex import Treinador, PokemonFogo
   """

   from .erros import EquipaCheia, ErroDoGinasio, SemPokemonComVida
   from .ginasio import Combate, Ginasio, Lider, Treinador
   from .pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta
   ```

3. Importa outra vez o `Treinador`, e escreve-o:

   ```bash
   python -c "from pokedex import Treinador; print(Treinador)"
   ```

   O que deves ver: `<class 'pokedex.ginasio.Treinador'>`. A classe foi importada do pacote, e continua a viver no módulo `pokedex.ginasio`.

4. Corre outra vez a demonstração, com `python -m pokedex.ginasio`. O que deves ver, antes da demonstração, uma linha nova:

   ```text
   <frozen runpy>:130: RuntimeWarning: 'pokedex.ginasio' found in sys.modules after import of package 'pokedex', but prior to execution of 'pokedex.ginasio'; this may result in unpredictable behaviour
   ```

   É um aviso, `RuntimeWarning`, e não um erro: a demonstração corre na mesma. O `__init__.py` importou o `pokedex.ginasio` antes de ele correr como programa, e o mesmo ficheiro ficava duas vezes na memória. No Python 3.9, o início da linha é outro, o caminho do ficheiro `runpy.py`, e aparece mais uma linha, `warn(RuntimeWarning(msg))`.

### Paragem 4

O `python -c "from pokedex import Treinador; print(Treinador)"` escreve a classe, e o `python -m pokedex.ginasio` corre, com o aviso no início.

Pensa antes de continuares: o `persistencia.py` ou o `menu.py`, quando existirem, precisam de entrar no `__init__.py` para se poderem importar? A resposta: não. Qualquer módulo do pacote importa-se pelo nome composto, como `pokedex.pokemon`. O `__init__.py` só põe à mão, no nome do pacote, o que quem usa o pacote mais precisa.

## Fase 5: O `__main__.py` é o programa do pacote

A demonstração sai do `ginasio.py` para um ficheiro próprio, o `__main__.py`, que corre com `python -m pokedex`. Rever: [O `__main__.py` é o programa do pacote](07-pacotes-e-serializacao.md#o-__main__py-é-o-programa-do-pacote).

1. Experimenta correr o pacote pelo nome:

   ```bash
   python -m pokedex
   ```

   O que deves ver, depois do caminho do Python do ambiente: `No module named pokedex.__main__; 'pokedex' is a package and cannot be directly executed`. O pacote só se corre pelo nome quando tem o `__main__.py`.

2. Cria o ficheiro `pokedex/__main__.py`, só com a docstring e os imports, e uma linha em branco no fim:

   ```python
   """A demonstração do pacote pokedex: corre com python3 -m pokedex, a partir da pasta do projeto.

   Quando se corre um pacote com python3 -m, o Python procura dentro dele um
   ficheiro chamado __main__.py e corre-o. É a demonstração que, até ao tema 06,
   estava no fim do ginasio.py: dois combates no ginásio de Cerulean, o terceiro
   recusado e o histórico.
   """

   import logging

   from .erros import SemPokemonComVida
   from .ginasio import Ginasio, Treinador
   from .pokemon import PokemonAgua, PokemonFogo, PokemonPlanta
   ```

   A docstring escreve `python3`, que é o comando fora do ambiente: com o ambiente ativo, escreves `python`.

3. No `pokedex/ginasio.py`, corta a demonstração do fim. Seleciona desde as duas linhas em branco antes do `if __name__ == "__main__":` até ao fim do ficheiro, e corta com Ctrl+X (Cmd+X no macOS). O ficheiro passa a acabar no método `anunciar_combates`. Cola no fim do `__main__.py`. Depois, no `__main__.py`, apaga as linhas em branco do início do que colaste e a linha do `if __name__ == "__main__":`. Seleciona as linhas que ficaram por baixo dela e tira-lhes os quatro espaços com Shift+Tab: no `__main__.py`, a demonstração corre sempre, e não precisa do `if`.

4. As classes `PokemonAgua`, `PokemonFogo` e `PokemonPlanta` só a demonstração as usava. No `pokedex/ginasio.py`, a linha do `.pokemon` fica só com a classe-mãe:

   ```python
   from .pokemon import Pokemon
   ```

5. No `pokedex/pokemon.py`, apaga a demonstração do fim, desde as duas linhas em branco antes do `if __name__ == "__main__":`. Com o `__init__.py` a importar os módulos, corrê-la com o `-m` dava o aviso da fase 4. O ficheiro passa a acabar no método `recuperar`. Na docstring, substitui o último parágrafo, o que começa por "O ficheiro ginasio.py, na mesma pasta", por este:

   ```text
   O ficheiro ginasio.py, no mesmo pacote, importa estas classes. A demonstração
   que estava no fim deste ficheiro saiu: a do pacote está no __main__.py.
   ```

6. Antes de correres, prevê: as linhas do registo vão começar por `[INFO] __main__`, como na fase 3? Corre `python -m pokedex`. O que deves ver: a saída da preparação, com `pokedex.ginasio` no lugar de `__main__` nas linhas do registo. O logger do ginásio tem o nome do módulo, e o `ginasio.py` já não é o programa que corre: é importado com o nome composto. Corre também `python -m pytest`. O que deves ver: `25 passed`.

### Paragem 5

O `python -m pokedex` mostra a demonstração completa, e o `ginasio.py` e o `pokemon.py` só definem classes e funções. Para conferires o teu `__main__.py`, compara-o com o da [pasta 07 dos exemplos](../../exemplos/python-avancado/pokemon/07-pacotes-e-serializacao/pokedex/__main__.py).

Pensa antes de continuares: porque é que o `__main__.py` não tem o `if __name__ == "__main__":`? A resposta: ninguém o importa. Só corre quando se escreve `python -m pokedex`, e aí é sempre o programa principal.

## Fase 6: Os testes ficam numa pasta à parte

Os dois ficheiros de testes passam para uma pasta `testes`, ao lado do pacote. Rever: [Os testes ficam numa pasta à parte](07-pacotes-e-serializacao.md#os-testes-ficam-numa-pasta-à-parte).

1. Cria uma pasta `testes` na pasta do projeto, ao lado da `pokedex`, e arrasta para lá o `test_pokemon.py` e o `test_ginasio.py`.

2. Corre os testes, a partir da pasta do projeto:

   ```bash
   python -m pytest
   ```

   A saída, desde a linha `collected`, é agora esta:

   ```text
   collected 25 items

   testes/test_ginasio.py ..........                                        [ 40%]
   testes/test_pokemon.py ...............                                   [100%]

   ============================== 25 passed in 0.03s ==============================
   ```

   O pytest encontrou sozinho a pasta `testes`, e cada linha começa pelo caminho do ficheiro. Os imports dos testes não mudaram: já usavam o nome composto, desde as fases 2 e 3.

3. Experimenta o pytest com o comando sozinho, sem o `python -m`. Com o ambiente ativo, o comando `pytest` existe.

   ```bash
   pytest
   ```

   O que deves ver, no fim:

   ```text
   ERROR testes/test_ginasio.py
   ERROR testes/test_pokemon.py
   !!!!!!!!!!!!!!!!!!! Interrupted: 2 errors during collection !!!!!!!!!!!!!!!!!!!!
   ```

   Mais acima, cada erro diz `ModuleNotFoundError: No module named 'pokedex'`. O `python -m` junta a pasta do terminal aos sítios onde o Python procura módulos, e o comando `pytest` sozinho não a junta.

4. A docstring do `testes/test_pokemon.py` ainda manda abrir o terminal "na pasta deste ficheiro". Com o terminal na pasta `testes`, o `python -m pytest` dá o mesmo erro do passo 3, porque a pasta do projeto não entra. Na linha 5, troca "na pasta deste ficheiro" por "na pasta do projeto". A linha fica assim:

   ```text
   correr, abre o terminal na pasta do projeto e escreve python3 -m pytest.
   ```

   Corre `python -m pytest`, que volta a dizer `25 passed`.

### Paragem 6

A pasta do projeto tem a pasta `pokedex`, com cinco módulos e o `__main__.py`, e a pasta `testes`, com os dois ficheiros de testes.

Pensa antes de continuares: porque é que os testes não vão para dentro da pasta `pokedex`? A resposta: o pacote é o que se instala e se dá a outras pessoas, e quem usa o ginásio não precisa dos testes. Os testes são de quem escreve o pacote.

## Fase 7: Serializar é escrever um objeto como texto

Crias o `persistencia.py`, com as funções que passam um Pokémon e um treinador para dicionários, e experimentas o JSON num programa pequeno, fora do pacote. Rever: [Serializar é escrever um objeto como texto](07-pacotes-e-serializacao.md#serializar-é-escrever-um-objeto-como-texto).

1. Na pasta do projeto, fora da pasta `pokedex`, cria o ficheiro `cliente.py`. É um programa que usa o pacote, como outro programa qualquer, e serve só para as experiências das fases 7 a 9:

   ```python
   """cliente.py: um programa pequeno que usa o pacote pokedex, como outro programa qualquer."""

   import json

   from pokedex import PokemonFogo

   charmander = PokemonFogo("Charmander", 90, 40)
   print(json.dumps(charmander))
   ```

   Corre-o com `python cliente.py`. O que deves ver, no fim:

   ```text
   TypeError: Object of type PokemonFogo is not JSON serializable
   ```

   O `json.dumps` não sabe escrever um objeto do ginásio em JSON. Só conhece textos, números, booleanos, `None`, listas e dicionários.

2. Cria o ficheiro `pokedex/persistencia.py`, com esta primeira versão:

   ```python
   """Guardar e carregar um treinador em JSON, o código das aulas de Python avançado.

   Serializar é passar um objeto para uma forma que se guarda num ficheiro, aqui um
   texto em JSON; desserializar é o caminho de volta. O JSON só conhece textos,
   números, booleanos, listas e dicionários: um Pokémon vai para o ficheiro como um
   dicionário com os seus dados, e volta a ser um objeto quando se carrega. O que
   se lê de um ficheiro pode ter sido mudado à mão, e por isso nada se aceita sem
   ser verificado.
   """

   from .ginasio import Treinador
   from .pokemon import Pokemon, PokemonPlanta


   def pokemon_para_dicionario(pokemon: Pokemon) -> dict:
       """Devolve um dicionário com os dados de um Pokémon, pronto para o JSON."""
       dados = {"nome": pokemon.nome, "tipo": pokemon.tipo, "vida": pokemon.vida, "ataque": pokemon.ataque}
       # Só as plantas têm regeneração: os outros Pokémon não levam o campo.
       if isinstance(pokemon, PokemonPlanta):
           dados["regeneracao"] = pokemon.regeneracao
       return dados


   def treinador_para_dicionario(treinador: Treinador) -> dict:
       """Devolve um dicionário com o nome do treinador e a lista da equipa."""
       return {"nome": treinador.nome, "equipa": [pokemon_para_dicionario(pokemon) for pokemon in treinador]}
   ```

   O `for pokemon in treinador` percorre a equipa, pelo `__iter__` do tema 06.

3. Substitui o `cliente.py` inteiro por esta versão, que passa o Ash para um dicionário e o dicionário para texto:

   ```python
   """cliente.py: um programa pequeno que usa o pacote pokedex, como outro programa qualquer."""

   import json

   from pokedex import PokemonAgua, PokemonFogo, PokemonPlanta, Treinador
   from pokedex.persistencia import treinador_para_dicionario

   ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20),
                                      PokemonAgua("Squirtle", 100, 30)])
   dados = treinador_para_dicionario(ash)
   print(json.dumps(dados, ensure_ascii=False, indent=2))
   ```

   Corre `python cliente.py`. O que deves ver:

   ```text
   {
     "nome": "Ash",
     "equipa": [
       {
         "nome": "Charmander",
         "tipo": "Fogo",
         "vida": 90,
         "ataque": 40
       },
       {
         "nome": "Bulbasaur",
         "tipo": "Planta",
         "vida": 110,
         "ataque": 25,
         "regeneracao": 20
       },
       {
         "nome": "Squirtle",
         "tipo": "Água",
         "vida": 100,
         "ataque": 30
       }
     ]
   }
   ```

   O `ensure_ascii=False` deixa o "Água" com o acento, e o `indent=2` põe cada dado na sua linha, com dois espaços por nível. São os argumentos do `json.dump` do 10.º ano.

### Paragem 7

O `python cliente.py` mostra o Ash em JSON, com o acento e uma linha por dado.

Pensa antes de continuares: o JSON não diz que o Charmander é da classe `PokemonFogo`. Como se vai saber a classe, ao carregar? A resposta: pelo tipo. Um Pokémon do tipo "Fogo" é um `PokemonFogo`, e só a planta tem um campo a mais, a regeneração.

## Fase 8: Um caminho é um objeto `Path`

O `persistencia.py` ganha a função que grava o treinador num ficheiro, com o `Path`, e o cliente guarda o Ash no `equipa.json`. Rever: [Um caminho é um objeto `Path`](07-pacotes-e-serializacao.md#um-caminho-é-um-objeto-path).

1. No `pokedex/persistencia.py`, substitui as duas linhas dos imports por estas quatro, com o `json` e o `Path`:

   ```python
   import json
   from pathlib import Path

   from .ginasio import Treinador
   from .pokemon import Pokemon, PokemonPlanta
   ```

2. No fim do `pokedex/persistencia.py`, depois de duas linhas em branco, acrescenta a função que grava:

   ```python
   def guardar_treinador(treinador: Treinador, caminho: Path) -> None:
       """Grava o treinador e a equipa no ficheiro do caminho, em JSON."""
       # O ensure_ascii=False deixa o "Água" escrito com acento, e o indent=2
       # parte o texto em linhas, para se ler o ficheiro num editor.
       texto = json.dumps(treinador_para_dicionario(treinador), ensure_ascii=False, indent=2)
       caminho.write_text(texto, encoding="utf-8")
   ```

3. Substitui o `cliente.py` inteiro por esta versão, que guarda o Ash:

   ```python
   """cliente.py: um programa pequeno que usa o pacote pokedex, como outro programa qualquer."""

   from pathlib import Path

   from pokedex import PokemonAgua, PokemonFogo, PokemonPlanta, Treinador
   from pokedex.persistencia import guardar_treinador

   ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20),
                                      PokemonAgua("Squirtle", 100, 30)])
   caminho = Path("equipa.json")
   guardar_treinador(ash, caminho)
   print(f"Guardado em {caminho.resolve()}")
   ```

   Corre `python cliente.py`. O que deves ver: `Guardado em`, e o caminho completo do ficheiro, a acabar em `ginasio-em-pacote/equipa.json`, ou em `ginasio-em-pacote\equipa.json` no Windows. O ficheiro `equipa.json` aparece no painel Explorer. Abre-o: tem o JSON da fase 7.

4. Corre agora o cliente a partir de outra pasta. Entra na pasta `pokedex` e corre o cliente que está na pasta de cima:

   ```bash
   cd pokedex
   python ../cliente.py
   ```

   No Windows, o segundo comando é `python ..\cliente.py`.

   O que deves ver: o caminho acaba agora em `pokedex/equipa.json`, e aparece um segundo `equipa.json`, dentro da pasta `pokedex`. Com `python ficheiro.py`, o Python procura os módulos na pasta do ficheiro, e por isso encontrou o `pokedex`; o `Path("equipa.json")` conta a partir da pasta do terminal. Apaga esse segundo `equipa.json`, o da pasta `pokedex`, e volta à pasta do projeto com `cd ..`.

### Paragem 8

Na pasta do projeto há um `equipa.json`, com o Ash e os três Pokémon, e não há nenhum dentro da pasta `pokedex`.

Pensa antes de continuares: um programa que guarda num caminho relativo, como `Path("equipa.json")`, guarda sempre no mesmo sítio? A resposta: não. Guarda na pasta de onde se corre o programa, e por isso duas pastas diferentes dão dois ficheiros diferentes.

## Fase 9: Desserializar é reconstruir e verificar

O `persistencia.py` ganha o caminho de volta. O Pokémon começa sem verificação, para veres o que acontece a um ficheiro mudado à mão, e depois passa a verificar cada campo. Rever: [Desserializar é reconstruir e verificar](07-pacotes-e-serializacao.md#desserializar-é-reconstruir-e-verificar).

1. Um ficheiro com problemas vai ter uma exceção própria. No fim do `pokedex/erros.py`, depois de duas linhas em branco, acrescenta:

   ```python
   class DadosInvalidos(ErroDoGinasio):
       """Um ficheiro de dados não tem a forma que o programa espera, e não se carrega."""
   ```

   No `pokedex/__init__.py`, substitui a linha `from .erros import` pela mesma, com a exceção nova à cabeça:

   ```python
   from .erros import DadosInvalidos, EquipaCheia, ErroDoGinasio, SemPokemonComVida
   ```

2. No `pokedex/persistencia.py`, substitui as linhas dos imports por estas, com a exceção nova e as duas classes que faltavam:

   ```python
   import json
   from pathlib import Path

   from .erros import DadosInvalidos
   from .ginasio import Treinador
   from .pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta
   ```

3. Ainda no `pokedex/persistencia.py`, a seguir aos imports e antes da `pokemon_para_dicionario`, acrescenta o dicionário que diz que classe cria cada tipo. Deixa uma linha em branco antes e duas depois, antes da função.

   ```python
   # Que classe cria cada tipo sem regeneração, ao carregar. A Planta tem um campo
   # a mais e trata-se à parte; um tipo que não está aqui, como "Pedra", é um
   # Pokémon simples, da classe-mãe.
   CLASSES_POR_TIPO = {"Fogo": PokemonFogo, "Água": PokemonAgua}
   ```

   Os valores do dicionário são as próprias classes, sem parênteses: uma classe é um valor, como uma função.

4. A seguir à `pokemon_para_dicionario`, acrescenta esta primeira versão da função de volta, que ainda não verifica nada:

   ```python
   def pokemon_de_dicionario(dados: object) -> Pokemon:
       """Cria um Pokémon a partir de um dicionário lido do JSON, ainda sem verificar nada."""
       nome, tipo, vida, ataque = dados["nome"], dados["tipo"], dados["vida"], dados["ataque"]
       if tipo == "Planta":
           return PokemonPlanta(nome, vida, ataque, dados["regeneracao"])
       if tipo in CLASSES_POR_TIPO:
           return CLASSES_POR_TIPO[tipo](nome, vida, ataque)
       return Pokemon(nome, tipo, vida, ataque)
   ```

   O `CLASSES_POR_TIPO[tipo]` dá a classe, e os parênteses a seguir criam o Pokémon com ela.

5. A seguir à `treinador_para_dicionario`, acrescenta a função de volta do treinador, que verifica a forma do ficheiro e passa cada Pokémon pela captura:

   ```python
   def treinador_de_dicionario(dados: object) -> Treinador:
       """Cria um treinador a partir de um dicionário lido do JSON, depois de o verificar.

       Cada Pokémon passa pela captura do treinador: uma equipa com mais de seis
       Pokémon lança EquipaCheia, como no jogo.
       """
       if not isinstance(dados, dict) or not isinstance(dados.get("nome"), str) \
               or not isinstance(dados.get("equipa"), list):
           raise DadosInvalidos("O ficheiro tem de ter o nome do treinador, em texto, e a lista da equipa.")
       pokemons = [pokemon_de_dicionario(pokemon) for pokemon in dados["equipa"]]
       return Treinador.com_equipa(dados["nome"], pokemons)
   ```

   A `\` no fim da linha do `if` continua a condição na linha seguinte, que é demasiado comprida para uma só.

6. No fim do ficheiro, a seguir à `guardar_treinador`, acrescenta a função que lê o ficheiro:

   ```python
   def carregar_treinador(caminho: Path) -> Treinador:
       """Lê o ficheiro do caminho e devolve o treinador, com a equipa.

       Lança DadosInvalidos se o texto não for JSON ou não tiver a forma de um
       treinador, e FileNotFoundError se o ficheiro não existir.
       """
       try:
           dados = json.loads(caminho.read_text(encoding="utf-8"))
       except json.JSONDecodeError as erro:
           raise DadosInvalidos(f"O ficheiro {caminho.name} não é JSON válido: {erro.msg}, na linha {erro.lineno}.")
       return treinador_de_dicionario(dados)
   ```

   O `JSONDecodeError` é a exceção do `json.loads` para um texto que não é JSON, e passa a `DadosInvalidos`, para quem chama só ter de apanhar uma exceção do ginásio.

7. Substitui o `cliente.py` inteiro por esta versão, que só carrega o `equipa.json` e mostra a equipa:

   ```python
   """cliente.py: um programa pequeno que usa o pacote pokedex, como outro programa qualquer."""

   from pathlib import Path

   from pokedex.persistencia import carregar_treinador

   treinador = carregar_treinador(Path("equipa.json"))
   for pokemon in treinador:
       print(f"{pokemon.nome}: {type(pokemon).__name__}, vida {pokemon.vida}")
   ```

   Corre `python cliente.py`. O que deves ver:

   ```text
   Charmander: PokemonFogo, vida 90
   Bulbasaur: PokemonPlanta, vida 110
   Squirtle: PokemonAgua, vida 100
   ```

   Os três voltaram a ser objetos, cada um da sua classe.

8. Muda o ficheiro à mão, como um jogador curioso faria. No `equipa.json`, na vida do Charmander, troca `90` por `"90"`, com as aspas, e guarda. Corre `python cliente.py`. O que deves ver, no fim:

   ```text
   TypeError: '<' not supported between instances of 'str' and 'int'
   ```

   O erro rebenta na linha 67 do `pokedex/pokemon.py`, o `if valor < VIDA_MINIMA:` do set da vida. O problema está no ficheiro, e o erro só aparece várias chamadas depois, longe da causa.

9. Para a verificação, a seguir ao `CLASSES_POR_TIPO`, depois de uma linha em branco, acrescenta os campos obrigatórios e a função que reconhece um inteiro:

   ```python
   CAMPOS_DE_UM_POKEMON = ("nome", "tipo", "vida", "ataque")


   def e_inteiro(valor: object) -> bool:
       """Diz se um valor lido do JSON é um número inteiro.

       Em Python, True e False também são int, e o isinstance aceitava-os. O type
       compara a classe exata, e por isso deixa-os de fora.
       """
       return type(valor) is int
   ```

   Antes da `pokemon_para_dicionario` ficam, como sempre entre duas funções, duas linhas em branco.

10. Substitui a `pokemon_de_dicionario` inteira por esta versão, que verifica cada campo antes de criar o Pokémon:

    ```python
    def pokemon_de_dicionario(dados: object) -> Pokemon:
        """Cria um Pokémon a partir de um dicionário lido do JSON, depois de o verificar.

        Lança DadosInvalidos se não vier um dicionário, se faltar um campo ou se um
        valor tiver o tipo errado. Os limites da vida e do ataque não se verificam
        aqui: são os sets do Pokémon que os corrigem, como na criação.
        """
        if not isinstance(dados, dict):
            raise DadosInvalidos("Cada Pokémon do ficheiro tem de ser um objeto JSON, entre chavetas.")
        for campo in CAMPOS_DE_UM_POKEMON:
            if campo not in dados:
                raise DadosInvalidos(f"Falta o campo {campo} num Pokémon do ficheiro.")
        nome, tipo, vida, ataque = dados["nome"], dados["tipo"], dados["vida"], dados["ataque"]
        if not isinstance(nome, str) or not isinstance(tipo, str):
            raise DadosInvalidos("O nome e o tipo de um Pokémon são textos.")
        if not e_inteiro(vida) or not e_inteiro(ataque):
            raise DadosInvalidos(f"A vida e o ataque de {nome} são números inteiros.")
        if tipo == "Planta":
            regeneracao = dados.get("regeneracao")
            if not e_inteiro(regeneracao):
                raise DadosInvalidos(f"A regeneração de {nome} é um número inteiro.")
            return PokemonPlanta(nome, vida, ataque, regeneracao)
        if tipo in CLASSES_POR_TIPO:
            return CLASSES_POR_TIPO[tipo](nome, vida, ataque)
        return Pokemon(nome, tipo, vida, ataque)
    ```

    Corre `python cliente.py`, com o `"90"` ainda no ficheiro. O que deves ver, no fim:

    ```text
    pokedex.erros.DadosInvalidos: A vida e o ataque de Charmander são números inteiros.
    ```

    A recusa chega antes de o Charmander ser criado, e a mensagem diz o que está mal no ficheiro.

11. No `equipa.json`, troca o `"90"` por `true`, sem aspas, e guarda. Antes de correres, prevê: o `true` passa a verificação? Corre `python cliente.py`. O que deves ver: a mesma recusa. Em Python, o `True` também é um `int`, e o `isinstance(True, int)` dava `True`. O `type(valor) is int` compara a classe exata, e o `type(True)` é `bool`.

12. No `equipa.json`, põe outra vez `90` na vida do Charmander, e apaga a vírgula do fim da linha 5, a do `"nome": "Charmander"`. Guarda e corre `python cliente.py`. O que deves ver, no fim:

    ```text
    pokedex.erros.DadosInvalidos: O ficheiro equipa.json não é JSON válido: Expecting ',' delimiter, na linha 6.
    ```

    A mensagem do módulo `json`, em inglês, quer dizer "esperava-se uma vírgula". O `json.loads` só dá pela falta na linha seguinte, a 6, e é essa que a mensagem aponta. Põe a vírgula outra vez, guarda e corre: a equipa volta a aparecer.

13. Apaga o `cliente.py` e o `equipa.json`, que serviram para as experiências. Corre `python -m pytest`. O que deves ver: `25 passed`.

### Paragem 9

A pasta do projeto já não tem o `cliente.py` nem o `equipa.json`. Para conferires o teu `persistencia.py`, compara-o com o da [pasta 07 dos exemplos](../../exemplos/python-avancado/pokemon/07-pacotes-e-serializacao/pokedex/persistencia.py). As funções estão aos pares, a de ida antes da de volta, e as duas do fim são as que os outros programas chamam.

Pensa antes de continuares: um ficheiro com `"vida": 500` é recusado? A resposta: não. O 500 é um inteiro, e passa a verificação. É o set da vida que o corrige para 150, como faz quando um Pokémon se cria com uma vida a mais.

## Fase 10: Testar a ida e volta numa pasta temporária

Escreves os seis testes da persistência, cada um com uma pasta só dele, a `tmp_path`. Rever: [Testar a ida e volta numa pasta temporária](07-pacotes-e-serializacao.md#testar-a-ida-e-volta-numa-pasta-temporária).

1. Cria o ficheiro `testes/test_persistencia.py`, com os imports de que os testes deste ficheiro precisam e o teste da ida e volta:

   ```python
   """Testes de guardar e carregar um treinador em JSON, o código das aulas de Python avançado.

   O tmp_path é uma fixture do próprio pytest: dá a cada teste uma pasta nova e
   vazia, onde ele pode escrever ficheiros sem mexer nos teus.
   """

   import json

   import pytest

   from pokedex.erros import DadosInvalidos, EquipaCheia
   from pokedex.ginasio import Treinador
   from pokedex.persistencia import carregar_treinador, guardar_treinador
   from pokedex.pokemon import Pokemon, PokemonFogo, PokemonPlanta


   def test_guardar_e_carregar_devolve_a_mesma_equipa(tmp_path):
       """Um treinador guardado e carregado outra vez tem os mesmos Pokémon, com as mesmas classes."""
       ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)])
       caminho = tmp_path / "equipa.json"

       guardar_treinador(ash, caminho)
       carregado = carregar_treinador(caminho)

       assert carregado.nome == "Ash"
       assert [type(pokemon) for pokemon in carregado] == [PokemonFogo, PokemonPlanta]
       assert [(p.nome, p.vida, p.ataque) for p in carregado] == [("Charmander", 90, 40), ("Bulbasaur", 110, 25)]
       assert carregado.equipa[1].regeneracao == 20
   ```

   Corre `python -m pytest`. O que deves ver: `26 passed`, e nenhum `equipa.json` novo na pasta do projeto. O ficheiro do teste ficou na pasta da `tmp_path`, fora do teu projeto.

2. No fim do ficheiro, acrescenta o teste que confirma o texto guardado:

   ```python
   def test_o_ficheiro_guardado_e_json_com_os_dados(tmp_path):
       """O ficheiro tem o nome do treinador e um dicionário por Pokémon, com o acento do tipo."""
       caminho = tmp_path / "equipa.json"
       guardar_treinador(Treinador.com_equipa("Misty", [Pokemon("Starmie", "Água", 120, 35)]), caminho)

       dados = json.loads(caminho.read_text(encoding="utf-8"))

       assert dados == {"nome": "Misty", "equipa": [{"nome": "Starmie", "tipo": "Água", "vida": 120, "ataque": 35}]}
       assert "Água" in caminho.read_text(encoding="utf-8")
   ```

   O primeiro `assert` compara o ficheiro, já lido com o `json.loads`, com o dicionário esperado. O segundo procura o "Água" no texto, tal como está no ficheiro.

3. Acrescenta os três testes das recusas. Cada um escreve o seu ficheiro com problemas, com o `write_text`:

   ```python
   def test_um_ficheiro_que_nao_e_json_e_recusado(tmp_path):
       """Um texto que não é JSON dá DadosInvalidos, e não o erro do módulo json."""
       caminho = tmp_path / "equipa.json"
       caminho.write_text("{ nome: Ash }", encoding="utf-8")

       with pytest.raises(DadosInvalidos):
           carregar_treinador(caminho)


   def test_um_pokemon_sem_ataque_e_recusado(tmp_path):
       """Um Pokémon a que falta um campo dá DadosInvalidos."""
       caminho = tmp_path / "equipa.json"
       caminho.write_text('{"nome": "Ash", "equipa": [{"nome": "Pikachu", "tipo": "Elétrico", "vida": 80}]}', encoding="utf-8")

       with pytest.raises(DadosInvalidos):
           carregar_treinador(caminho)


   def test_uma_vida_em_texto_e_recusada(tmp_path):
       """A vida "90", entre aspas, é um texto, e não se aceita."""
       caminho = tmp_path / "equipa.json"
       caminho.write_text('{"nome": "Ash", "equipa": [{"nome": "Charmander", "tipo": "Fogo", "vida": "90", "ataque": 40}]}',
                          encoding="utf-8")

       with pytest.raises(DadosInvalidos):
           carregar_treinador(caminho)
   ```

   Os textos JSON estão entre plicas, para as aspas do JSON ficarem dentro deles sem mais nada. Corre `python -m pytest`. O que deves ver: `30 passed`.

4. Acrescenta o último teste, com um ficheiro de sete Pokémon:

   ```python
   def test_uma_equipa_de_sete_no_ficheiro_e_recusada(tmp_path):
       """O ficheiro passa pela captura: sete Pokémon dão EquipaCheia, como no jogo."""
       sete = [{"nome": f"Geodude {n}", "tipo": "Pedra", "vida": 50, "ataque": 20} for n in range(1, 8)]
       caminho = tmp_path / "equipa.json"
       caminho.write_text(json.dumps({"nome": "Brock", "equipa": sete}), encoding="utf-8")

       with pytest.raises(EquipaCheia):
           carregar_treinador(caminho)
   ```

   Corre `python -m pytest`. A saída, desde a linha `collected`, é esta:

   ```text
   collected 31 items

   testes/test_ginasio.py ..........                                        [ 32%]
   testes/test_persistencia.py ......                                       [ 51%]
   testes/test_pokemon.py ...............                                   [100%]

   ============================== 31 passed in 0.03s ==============================
   ```

   A recusa é a `EquipaCheia`, e não a `DadosInvalidos`: os sete Pokémon estão bem escritos, e é o `com_equipa`, pela captura, que recusa o sétimo.

5. Põe um teste à prova. No `pokedex/persistencia.py`, na linha do `json.dumps` da `guardar_treinador`, apaga o `ensure_ascii=False, ` e guarda. Corre `python -m pytest`. O que deves ver: `1 failed, 30 passed`, e o teste que falha é o `test_o_ficheiro_guardado_e_json_com_os_dados`, no segundo `assert`. O primeiro passa, porque o `json.loads` volta a ler o `\u00c1` como "Á". O segundo procura o "Água" no texto do ficheiro, e lá está `\u00c1gua`. Repõe o `ensure_ascii=False, ` e confirma que voltam os `31 passed`.

### Paragem 10

O `python -m pytest` diz `31 passed`, e a pasta do projeto não ganhou nenhum `equipa.json`.

Pensa antes de continuares: porque é que o teste da ida e volta confirma a classe de cada Pokémon, e não só o nome e os números? A resposta: uma `pokemon_de_dicionario` que criasse sempre um `Pokemon` simples dava os mesmos nomes e números, mas o Charmander perdia a vantagem contra as plantas. A classe é o que se perdia mais facilmente pelo caminho.

## Fase 11: O menu só pergunta e mostra

O domínio ganha a cura da equipa, e escreves o menu do treinador, a primeira interface do pacote, uma parte de cada vez. Rever: [O menu só pergunta e mostra](07-pacotes-e-serializacao.md#o-menu-só-pergunta-e-mostra).

1. A cura é uma regra do jogo, e por isso entra no domínio, antes de qualquer interface. No `pokedex/pokemon.py`, a seguir ao método `verificar_vida`, acrescenta:

   ```python
       def curar(self) -> None:
           """Põe a vida no máximo, 150, mesmo que o Pokémon esteja KO."""
           self.vida = VIDA_MAXIMA
   ```

   Na docstring do início do `pokemon.py`, antes do último parágrafo, o que começa por "O ficheiro ginasio.py, no mesmo pacote", acrescenta este parágrafo e uma linha em branco:

   ```text
   Versão do tema 07: o ficheiro passou para o pacote pokedex, e o Pokémon ganhou
   o método curar, para o centro Pokémon do menu e da janela.
   ```

2. No `pokedex/ginasio.py`, a seguir ao método `pokemons_com_vida` do `Treinador`, acrescenta:

   ```python
       def curar_equipa(self) -> None:
           """Põe a vida de todos os Pokémon da equipa no máximo, como um centro Pokémon."""
           for pokemon in self:
               pokemon.curar()
   ```

   Na docstring do início do `ginasio.py`, substitui o último parágrafo, o que começa por "As classes de Pokémon vêm do ficheiro", por este, que conta o que mudou neste tema:

   ```text
   No tema 07, este ficheiro passou para o pacote pokedex, com os outros. As
   classes de Pokémon vêm do pokemon.py, e as exceções do erros.py, do mesmo
   pacote. A demonstração que estava no fim deste ficheiro passou para o
   __main__.py do pacote, e corre com python3 -m pokedex. O treinador ganhou
   também o curar_equipa, que o menu e a janela usam.
   ```

   Corre `python -m pytest`. O que deves ver: `31 passed`.

3. Cria o ficheiro `pokedex/menu.py`, com esta primeira versão, que só mostra a equipa e sai:

   ```python
   """Menu do treinador no terminal: a primeira interface do pacote pokedex.

   O menu lê o que o utilizador escolhe, chama os métodos das classes do pacote e
   mostra o que acontece, ou a mensagem da exceção quando o jogo recusa. As regras
   do jogo estão nas classes, e não aqui: a janela do tkinter usa as mesmas.

   Corre-se, a partir da pasta do projeto, com python3 -m pokedex.menu ou, depois
   de instalar o pacote, com o comando pokedex-menu.
   """

   from pathlib import Path

   from .erros import ErroDoGinasio
   from .ginasio import Ginasio, Lider, Treinador
   from .persistencia import carregar_treinador
   from .pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

   # O ficheiro da equipa fica na pasta de onde se corre o menu.
   FICHEIRO_DA_EQUIPA = Path("equipa.json")

   OPCOES = """
   1. Ver a equipa
   2. Capturar um Pokémon
   3. Desafiar o ginásio de Cerulean
   4. Curar a equipa
   5. Guardar a equipa
   0. Sair"""


   def criar_ginasio() -> Ginasio:
       """Cria o ginásio de Cerulean, com a Misty como líder e dois Pokémon de água."""
       misty = Lider.com_equipa("Misty", [PokemonAgua("Starmie", 120, 35), PokemonAgua("Staryu", 80, 25)])
       return Ginasio("Cerulean", misty)


   def criar_ash() -> Treinador:
       """Cria o Ash com a equipa do início: o Charmander e o Bulbasaur."""
       return Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)])


   def treinador_inicial() -> Treinador:
       """Carrega o treinador do ficheiro da equipa, se existir; senão, cria o Ash.

       Se o ficheiro existir mas não se puder carregar, lança DadosInvalidos, ou
       EquipaCheia, se a equipa do ficheiro tiver mais de seis Pokémon.
       """
       if FICHEIRO_DA_EQUIPA.exists():
           return carregar_treinador(FICHEIRO_DA_EQUIPA)
       return criar_ash()


   def mostrar_equipa(treinador: Treinador) -> None:
       """Escreve uma linha por Pokémon da equipa, com o tipo e a vida."""
       print(f"\nEquipa de {treinador.nome}:")
       for numero, pokemon in enumerate(treinador, start=1):
           print(f"  {numero}. {pokemon.nome} ({pokemon.tipo}), vida {pokemon.vida}")


   def main() -> None:
       """Mostra o menu e faz a opção escolhida, até o utilizador escolher sair."""
       # Um ficheiro estragado, ou com uma equipa de sete, chega aqui como uma
       # exceção do jogo: o menu mostra a mensagem e não arranca.
       try:
           treinador = treinador_inicial()
       except ErroDoGinasio as erro:
           print(f"Não foi possível carregar a equipa: {erro}")
           return
       ginasio = criar_ginasio()
       while True:
           print(OPCOES)
           opcao = input("Escolhe uma opção: ").strip()
           if opcao == "1":
               mostrar_equipa(treinador)
           elif opcao == "0":
               print("Até à próxima!")
               return
           else:
               print("Opção desconhecida.")


   if __name__ == "__main__":
       main()
   ```

   O `enumerate(treinador, start=1)` dá, a cada volta, o número e o Pokémon, a contar de 1. O `ginasio` ainda não se usa: as opções que o usam vêm no passo seguinte.

4. Corre o menu, com `python -m pokedex.menu`. Escolhe a 1, para veres a equipa, e depois a 0. O que deves ver, depois das seis linhas das opções, com o que escreves a seguir a cada pergunta:

   ```text
   Escolhe uma opção: 1

   Equipa de Ash:
     1. Charmander (Fogo), vida 90
     2. Bulbasaur (Planta), vida 110
   ```

   A seguir, as opções aparecem outra vez, e a opção 0 escreve `Até à próxima!`. Não há `equipa.json` na pasta, e por isso o menu criou o Ash.

5. Agora as opções que chamam o domínio. No `pokedex/menu.py`, substitui a linha do import da `persistencia` por esta, com a função que guarda:

   ```python
   from .persistencia import carregar_treinador, guardar_treinador
   ```

   No `main`, substitui tudo o que está a seguir à linha do `input`, do `if opcao == "1":` até ao `print("Opção desconhecida.")`, por este bloco:

   ```python
           # Cada opção chama um método das classes; uma recusa do jogo chega aqui
           # como exceção, e o menu só tem de mostrar a mensagem.
           try:
               if opcao == "1":
                   mostrar_equipa(treinador)
               elif opcao == "3":
                   ginasio.combater(treinador)
                   print(ginasio.combates[-1].resumo())
               elif opcao == "4":
                   treinador.curar_equipa()
                   print("A equipa está curada.")
               elif opcao == "5":
                   guardar_treinador(treinador, FICHEIRO_DA_EQUIPA)
                   print(f"Equipa guardada em {FICHEIRO_DA_EQUIPA}.")
               elif opcao == "0":
                   print("Até à próxima!")
                   return
               else:
                   print("Opção desconhecida.")
           except ErroDoGinasio as erro:
               print(f"Recusado: {erro}")
   ```

   O `combates[-1]` é o último combate do histórico, o que acabou de acontecer.

6. Corre o menu e escolhe a opção 3 quatro vezes. O que deves ver, ao fim das três primeiras, os resumos dos combates, `Ash com Charmander: venceu Misty`, `Ash com Bulbasaur: venceu Ash` e outra vez `Ash com Bulbasaur: venceu Ash`. À quarta, a Misty já não tem Pokémon com vida:

   ```text
   Escolhe uma opção: 3
   Combate recusado em Cerulean: Ash contra Misty, sem Pokémon com vida.
   Recusado: Não há combate em Cerulean: um dos treinadores não tem Pokémon com vida.
   ```

   A primeira linha vem do registo do ginásio. O menu não configura o registo, e por isso aparece só o aviso, sem o nível nem o nome. A segunda é o menu a mostrar a mensagem da exceção. Escolhe depois a opção 4, a 1, a 5 e a 0. O que deves ver: `A equipa está curada.`, a equipa com a vida 150 nos dois, `Equipa guardada em equipa.json.` e `Até à próxima!`. O `equipa.json` aparece no painel Explorer.

7. Corre o menu outra vez e escolhe a opção 1. O que deves ver: o Charmander e o Bulbasaur com a vida 150. O menu encontrou o `equipa.json` e carregou o Ash que guardaste. Sai com a opção 0.

8. Falta a captura. No `pokedex/menu.py`, a seguir à função `mostrar_equipa`, acrescenta estas duas funções:

   ```python
   def pedir_inteiro(pergunta: str) -> int:
       """Pergunta até o utilizador escrever um número inteiro, e devolve-o."""
       while True:
           texto = input(pergunta)
           try:
               return int(texto)
           except ValueError:
               print("Escreve um número inteiro.")


   def capturar(treinador: Treinador) -> None:
       """Pergunta os dados de um Pokémon novo e pede ao treinador que o capture.

       Se a equipa estiver cheia, a exceção do treinador sobe para o main, que
       mostra a mensagem.
       """
       nome = input("Nome: ").strip()
       tipo = input("Tipo (Fogo, Água ou Planta): ").strip()
       # O tipo verifica-se logo: não vale a pena pedir os números de um Pokémon
       # que não se pode criar.
       if tipo not in ("Fogo", "Água", "Planta"):
           print(f"Não há Pokémon do tipo {tipo} neste jogo.")
           return
       vida = pedir_inteiro("Vida: ")
       ataque = pedir_inteiro("Ataque: ")
       if tipo == "Fogo":
           pokemon = PokemonFogo(nome, vida, ataque)
       elif tipo == "Água":
           pokemon = PokemonAgua(nome, vida, ataque)
       else:
           pokemon = PokemonPlanta(nome, vida, ataque, pedir_inteiro("Regeneração: "))
       treinador.capturar(pokemon)
       print(f"{treinador.nome} capturou {pokemon.nome}.")
   ```

   No `main`, entre a opção 1 e a opção 3, acrescenta a opção 2. As duas primeiras opções ficam assim:

   ```python
               if opcao == "1":
                   mostrar_equipa(treinador)
               elif opcao == "2":
                   capturar(treinador)
   ```

9. Corre o menu e escolhe a opção 2 duas vezes. Na primeira, captura um Pikachu do tipo `Elétrico`. Na segunda, um Vulpix do tipo `Fogo`, e escreve `muita` na vida antes de escreveres `70`, e depois `30` no ataque. O que deves ver:

   ```text
   Escolhe uma opção: 2
   Nome: Pikachu
   Tipo (Fogo, Água ou Planta): Elétrico
   Não há Pokémon do tipo Elétrico neste jogo.
   ```

   ```text
   Escolhe uma opção: 2
   Nome: Vulpix
   Tipo (Fogo, Água ou Planta): Fogo
   Vida: muita
   Escreve um número inteiro.
   Vida: 70
   Ataque: 30
   Ash capturou Vulpix.
   ```

   A opção 1 mostra agora três Pokémon. Sai com a 0, sem guardar.

10. Estraga o ficheiro, para veres a verificação a proteger o menu. No `equipa.json`, troca o `150` da vida do Charmander por `"150"`, com aspas, e guarda. Corre o menu. O que deves ver: `Não foi possível carregar a equipa: A vida e o ataque de Charmander são números inteiros.`, e o menu acaba. Apaga o `equipa.json`, e o menu volta a começar com o Ash.

### Paragem 11

O menu tem as cinco opções a funcionar. Para conferires o teu `menu.py`, compara-o com o da [pasta 07 dos exemplos](../../exemplos/python-avancado/pokemon/07-pacotes-e-serializacao/pokedex/menu.py). As funções de cima preparam o jogo e fazem as perguntas, e o `main` junta-as num ciclo; nenhuma linha do menu decide uma regra do jogo.

Pensa antes de continuares: o menu verifica se o tipo é Fogo, Água ou Planta, antes de pedir os números. Isso não é uma regra do jogo na interface? A resposta: não. O menu precisa de saber que classe criar, e só conhece estas três. Uma regra do jogo, como o limite de seis, decide o que o treinador pode fazer, e essa está no `capturar` do `Treinador`.

## Fase 12: Uma janela é feita de elementos

Começas a janela do treinador, com a lista da equipa e a etiqueta das mensagens. Rever: [Uma janela é feita de elementos](07-pacotes-e-serializacao.md#uma-janela-é-feita-de-elementos).

1. Cria o ficheiro `pokedex/janela.py`, com esta primeira versão, sem botões:

   ```python
   """Janela do treinador, com o tkinter: a segunda interface do pacote pokedex.

   A janela mostra a equipa numa lista e tem botões que chamam os métodos das
   classes do pacote, como as opções do menu. Não tem regras do jogo: quando o
   pacote recusa alguma coisa, a janela mostra a mensagem da exceção, por baixo dos
   botões. Também não usa ficheiros: começa sempre com a equipa do Ash, e guardar
   a equipa em JSON é com o menu.

   Corre-se, a partir da pasta do projeto, com python3 -m pokedex.janela.
   """

   import tkinter as tk

   from .ginasio import Ginasio, Treinador
   from .menu import criar_ash, criar_ginasio


   class JanelaDoTreinador:
       """A janela de um treinador: a lista da equipa, a captura e os botões do jogo."""

       def __init__(self, raiz: tk.Tk, treinador: Treinador, ginasio: Ginasio) -> None:
           """Cria os elementos da janela na raiz e mostra a equipa do treinador."""
           self.treinador = treinador
           self.ginasio = ginasio
           raiz.title(f"Pokédex de {treinador.nome}")

           self.lista = tk.Listbox(raiz, width=45, height=7)
           self.lista.pack(padx=10, pady=10)

           self.mensagem = tk.Label(raiz, text="", wraplength=380)
           self.mensagem.pack(padx=10, pady=(0, 10))
           self.mostrar_equipa()

       def mostrar_equipa(self) -> None:
           """Apaga a lista e volta a escrever uma linha por Pokémon da equipa."""
           self.lista.delete(0, tk.END)
           for pokemon in self.treinador:
               self.lista.insert(tk.END, f"{pokemon.nome} ({pokemon.tipo}), vida {pokemon.vida}")


   def main() -> None:
       """Abre a janela do treinador e fica à espera dos cliques, até se fechar a janela."""
       raiz = tk.Tk()
       JanelaDoTreinador(raiz, criar_ash(), criar_ginasio())
       # O mainloop fica à espera dos eventos da janela, como os cliques, e só
       # termina quando a janela se fecha.
       raiz.mainloop()


   if __name__ == "__main__":
       main()
   ```

   A janela começa o jogo com duas funções do menu, a `criar_ash` e a `criar_ginasio`, e por isso as duas interfaces começam com o mesmo Ash e o mesmo ginásio. O `wraplength=380` parte o texto da etiqueta em linhas, quando passa dos 380 pontos de largura.

2. Corre a janela:

   ```bash
   python -m pokedex.janela
   ```

   O que deves ver: uma janela com o título "Pokédex de Ash" e uma lista com duas linhas, "Charmander (Fogo), vida 90" e "Bulbasaur (Planta), vida 110". A etiqueta das mensagens está por baixo, ainda vazia. O terminal fica parado enquanto a janela está aberta. Fecha a janela, e o terminal fica livre outra vez.

3. Tira o `mainloop`, para veres para que serve. No `main`, põe um `#` no início da linha `raiz.mainloop()` e guarda. Corre outra vez a janela. O que deves ver: o programa acaba logo, e a janela não fica no ecrã. Sem o `mainloop`, nada fica à espera dos eventos, o programa chega ao fim, e a janela fecha com ele. Tira o `#` e guarda.

### Paragem 12

A janela abre com a lista da equipa e fecha quando carregas no botão de fechar da própria janela.

Pensa antes de continuares: se guardares no menu uma equipa diferente, a janela mostra-a? A resposta: não. A janela não lê o `equipa.json`: começa sempre com o Ash do `criar_ash`. Guardar e carregar a equipa é trabalho do menu.

## Fase 13: Um botão recebe o método, sem parênteses

A janela ganha dois botões, cada um ligado a um método que chama o domínio. Rever: [Um botão recebe o método, sem parênteses](07-pacotes-e-serializacao.md#um-botão-recebe-o-método-sem-parênteses).

1. No `pokedex/janela.py`, antes da linha `from .ginasio import Ginasio, Treinador`, acrescenta o import da exceção do ginásio, que os botões vão apanhar:

   ```python
   from .erros import ErroDoGinasio
   ```

2. No `__init__` da `JanelaDoTreinador`, entre o `self.lista.pack(padx=10, pady=10)` e o `self.mensagem = tk.Label(...)`, acrescenta a moldura dos botões, com uma linha em branco antes e outra depois:

   ```python
           # Cada botão recebe o método, sem parênteses: o tkinter chama-o quando
           # se carrega no botão. Com parênteses, o método corria já, ao criar a janela.
           botoes = tk.Frame(raiz)
           botoes.pack(pady=10)
           tk.Button(botoes, text="Desafiar a Misty", command=self.desafiar).pack(side="left")
           tk.Button(botoes, text="Curar a equipa", command=self.curar).pack(side="left")
   ```

   O `tk.Frame` é uma moldura, um elemento que junta outros. Os botões ficam dentro dela, lado a lado, com o `side="left"`.

3. A seguir ao método `mostrar_equipa`, acrescenta os dois métodos dos botões:

   ```python
       def desafiar(self) -> None:
           """Faz um combate no ginásio e mostra o resultado, ou a recusa."""
           try:
               self.ginasio.combater(self.treinador)
           except ErroDoGinasio as erro:
               self.mensagem.config(text=f"Recusado: {erro}")
               return
           self.mensagem.config(text=self.ginasio.combates[-1].resumo())
           self.mostrar_equipa()

       def curar(self) -> None:
           """Cura a equipa e volta a mostrá-la."""
           self.treinador.curar_equipa()
           self.mensagem.config(text="A equipa está curada.")
           self.mostrar_equipa()
   ```

   O `config` troca o texto da etiqueta pelo que vem no argumento `text`.

4. Corre a janela, com `python -m pokedex.janela`, e carrega quatro vezes em "Desafiar a Misty". O que deves ver: depois do primeiro clique, a etiqueta mostra "Ash com Charmander: venceu Misty" e a lista "Charmander (Fogo), vida 0". Depois do segundo e do terceiro, "Ash com Bulbasaur: venceu Ash", e o Bulbasaur fica com 85. O quarto mostra "Recusado: Não há combate em Cerulean: um dos treinadores não tem Pokémon com vida." Os ataques de cada combate continuam a aparecer no terminal, porque os escreve o ginásio, com o `print`.

5. Carrega em "Curar a equipa". O que deves ver: a lista com a vida 150 nos dois, e a mensagem "A equipa está curada." Fecha a janela e abre-a outra vez: o Ash volta com a vida 90 e 110, porque a janela não guarda nada.

6. Agora, os parênteses que não se põem. No botão "Curar a equipa", escreve `command=self.curar()`, com os parênteses, guarda e corre a janela. O que deves ver: a janela não abre, e o terminal acaba em `AttributeError: 'JanelaDoTreinador' object has no attribute 'mensagem'`. Com os parênteses, o `curar` correu ao criar o botão, antes de existir a etiqueta das mensagens, que só se cria mais abaixo. Tira os parênteses e guarda.

### Paragem 13

A janela tem dois botões a funcionar, e cada um chama um método do domínio.

Pensa antes de continuares: no `desafiar`, porque é que o `mostrar_equipa` vem depois do `except`, e não antes do `try`? A resposta: a lista só muda quando há combate. Com a recusa, o método sai no `return`, e a lista fica como estava, porque nada mudou no domínio.

## Fase 14: A janela só mostra o que o domínio decide

A janela ganha os campos da captura e o botão "Capturar", que deixa as recusas ao treinador. Rever: [A janela só mostra o que o domínio decide](07-pacotes-e-serializacao.md#a-janela-só-mostra-o-que-o-domínio-decide).

1. No `pokedex/janela.py`, a seguir à linha `from .menu import criar_ash, criar_ginasio`, acrescenta o import das classes de Pokémon e, depois de uma linha em branco, a lista dos tipos:

   ```python
   from .pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

   TIPOS = ["Fogo", "Água", "Planta"]
   ```

2. No `__init__`, entre o `self.lista.pack(padx=10, pady=10)` e o comentário dos botões, acrescenta o formulário da captura, com uma linha em branco antes e outra depois:

   ```python
           # A captura: um campo para cada dado do Pokémon novo. O StringVar guarda
           # o tipo escolhido no menu de opções.
           formulario = tk.Frame(raiz)
           formulario.pack(padx=10)
           self.campos = {}
           for linha, rotulo in enumerate(["Nome", "Vida", "Ataque", "Regeneração (plantas)"]):
               tk.Label(formulario, text=rotulo).grid(row=linha, column=0, sticky="w")
               campo = tk.Entry(formulario, width=20)
               campo.grid(row=linha, column=1)
               self.campos[rotulo] = campo
           self.tipo = tk.StringVar(value=TIPOS[0])
           tk.OptionMenu(formulario, self.tipo, *TIPOS).grid(row=0, column=2, padx=5)
   ```

   Dentro da moldura `formulario`, o `grid` arruma os elementos por linhas e colunas: a etiqueta na coluna 0 e o campo, um `tk.Entry`, na coluna 1. O `sticky="w"` encosta a etiqueta à esquerda, a oeste. O dicionário `self.campos` guarda cada campo pelo nome da etiqueta. O `tk.OptionMenu` é o menu de opções do tipo, e o `*TIPOS` entrega-lhe os três textos da lista como três argumentos separados.

3. Na moldura dos botões, antes da linha do botão "Desafiar a Misty", acrescenta o botão da captura:

   ```python
           tk.Button(botoes, text="Capturar", command=self.capturar).pack(side="left")
   ```

4. A seguir ao método `mostrar_equipa`, antes do `desafiar`, acrescenta o método da captura:

   ```python
       def capturar(self) -> None:
           """Cria o Pokémon dos campos e pede ao treinador que o capture."""
           nome = self.campos["Nome"].get().strip()
           tipo = self.tipo.get()
           try:
               vida = int(self.campos["Vida"].get())
               ataque = int(self.campos["Ataque"].get())
               if tipo == "Planta":
                   pokemon = PokemonPlanta(nome, vida, ataque, int(self.campos["Regeneração (plantas)"].get()))
               elif tipo == "Água":
                   pokemon = PokemonAgua(nome, vida, ataque)
               else:
                   pokemon = PokemonFogo(nome, vida, ataque)
               self.treinador.capturar(pokemon)
           except ValueError:
               self.mensagem.config(text="A vida, o ataque e a regeneração são números inteiros.")
               return
           except ErroDoGinasio as erro:
               self.mensagem.config(text=f"Recusado: {erro}")
               return
           self.mensagem.config(text=f"{self.treinador.nome} capturou {pokemon.nome}.")
           self.mostrar_equipa()
   ```

   O `get()` de um campo devolve o texto que lá está, e o do `self.tipo` devolve o tipo escolhido.

5. Corre a janela. O que deves ver: por baixo da lista, as quatro etiquetas com os seus campos e, ao lado do campo do nome, o menu de opções com "Fogo". Os botões são agora três. Experimenta estas três capturas, pela ordem:

   - Vulpix, Fogo, vida `muita`, ataque `30`: a etiqueta mostra "A vida, o ataque e a regeneração são números inteiros.", e a lista não muda.
   - Vulpix, Fogo, vida `70`, ataque `30`: "Ash capturou Vulpix.", e a lista ganha a linha "Vulpix (Fogo), vida 70".
   - Oddish, Planta (escolhida no menu de opções), vida `60`, ataque `20`, regeneração `15`: "Ash capturou Oddish."

   Carrega mais duas vezes em "Capturar", com o Oddish ainda nos campos. O que deves ver: a equipa chega aos seis, e o clique seguinte mostra "Recusado: Ash já tem 6 Pokémon e não pode capturar Oddish." Fecha a janela.

### Paragem 14

A janela tem os três botões e os campos da captura a funcionar, e mostra as recusas na etiqueta. Para conferires o teu `janela.py`, compara-o com o da [pasta 07 dos exemplos](../../exemplos/python-avancado/pokemon/07-pacotes-e-serializacao/pokedex/janela.py). O `__init__` cria os elementos de cima para baixo, pela ordem em que aparecem na janela. Cada método de botão chama o domínio, mostra a mensagem e, se alguma coisa mudou, volta a escrever a lista.

Pensa antes de continuares: onde está, no código da janela, o limite de seis Pokémon? A resposta: em lado nenhum. A janela pede a captura ao `Treinador`, que lança a `EquipaCheia`, e só mostra a mensagem. A janela nunca mexe no `self.treinador.equipa` diretamente.

## Fase 15: O `pyproject.toml` é a ficha do pacote

Escreves a ficha do pacote e instalas o `pokedex` no ambiente, como uma biblioteca. Rever: [O `pyproject.toml` é a ficha do pacote](07-pacotes-e-serializacao.md#o-pyprojecttoml-é-a-ficha-do-pacote).

1. Confirma que, fora da pasta do projeto, o pacote não se encontra. Sobe para a pasta de cima e experimenta importá-lo:

   ```bash
   cd ..
   python -c "import pokedex"
   ```

   O que deves ver, no fim: `ModuleNotFoundError: No module named 'pokedex'`. Volta à pasta do projeto com `cd ginasio-em-pacote`.

2. Na pasta do projeto, ao lado das pastas `pokedex` e `testes`, cria o ficheiro `pyproject.toml`, com esta primeira versão:

   ```toml
   # pyproject.toml: a ficha do pacote pokedex, o que o pip lê para o instalar.

   [build-system]
   requires = ["setuptools>=64"]
   build-backend = "setuptools.build_meta"

   [project]
   name = "pokedex"
   version = "0.7.0"
   description = "O ginásio Pokémon das aulas de Python avançado, num pacote com um menu e uma janela."
   requires-python = ">=3.9"

   [tool.setuptools]
   packages = ["pokedex"]
   ```

   O `[build-system]` diz que ferramenta prepara o pacote, o `[project]` tem os metadados, e o `[tool.setuptools]` diz que pasta é o pacote, para os testes ficarem de fora.

3. Instala o pacote no ambiente, com o ponto no fim, que quer dizer "esta pasta". O `pip` descarrega o setuptools da internet, para preparar o pacote:

   ```bash
   python -m pip install .
   ```

   O que deves ver: linhas com `Installing build dependencies`, `Building wheel for pokedex` e, perto do fim, `Successfully installed pokedex-0.7.0`. No painel Explorer podem aparecer duas pastas novas, `build` e `pokedex.egg-info`, que a instalação deixa. Com o Python 3.9, aparece também um aviso que começa por `DEPRECATION`. As últimas linhas podem ser um aviso sobre a versão do `pip`. Nenhum dos dois é um erro. Se aparecer outra coisa, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

4. Confirma a instalação, de fora da pasta do projeto:

   ```bash
   cd ..
   python -c "import pokedex; print(pokedex.__file__)"
   python -m pokedex
   ```

   O que deves ver: o primeiro comando escreve um caminho dentro da `.venv`, a acabar em `site-packages/pokedex/__init__.py`. O segundo corre a demonstração dos combates, a partir de uma pasta onde não há nenhum `pokedex`. Regressa depois à pasta do projeto, com `cd ginasio-em-pacote`.

5. Vê os metadados do pacote instalado:

   ```bash
   python -m pip show pokedex
   ```

   O que deves ver, entre outras linhas: `Name: pokedex`, `Version: 0.7.0` e `Summary:` com a descrição. O `Location` é a pasta `site-packages` da `.venv`.

### Paragem 15

O `pokedex` está instalado no ambiente, e importa-se de qualquer pasta.

Pensa antes de continuares: se agora mudares uma mensagem no `pokedex/ginasio.py`, o `python -m pokedex` corrido na pasta de cima mostra a mudança? A resposta: não. Fora da pasta do projeto, o Python usa a cópia instalada na `.venv`. A mudança só lá chega quando instalares outra vez, com `python -m pip install .`.

## Fase 16: Um ponto de entrada é um comando

A ficha do pacote ganha um ponto de entrada, e o menu passa a abrir com o comando `pokedex-menu`. Rever: [Um ponto de entrada é um comando](07-pacotes-e-serializacao.md#um-ponto-de-entrada-é-um-comando).

1. Experimenta o comando antes de ele existir:

   ```bash
   pokedex-menu
   ```

   O que deves ver: o terminal não conhece o comando. Em macOS, a mensagem é `zsh: command not found: pokedex-menu`. No PowerShell, a mensagem diz `The term 'pokedex-menu' is not recognized`.

2. No `pyproject.toml`, entre a secção `[project]` e a `[tool.setuptools]`, acrescenta a secção dos comandos, com uma linha em branco antes e outra depois:

   ```toml
   # Depois de instalar o pacote, o comando pokedex-menu corre a função main do
   # pokedex/menu.py.
   [project.scripts]
   pokedex-menu = "pokedex.menu:main"
   ```

3. Instala outra vez o pacote, com `python -m pip install .`. O que deves ver, perto do fim, a troca da versão instalada pela nova:

   ```text
     Attempting uninstall: pokedex
       Found existing installation: pokedex 0.7.0
       Uninstalling pokedex-0.7.0:
         Successfully uninstalled pokedex-0.7.0
   Successfully installed pokedex-0.7.0
   ```

4. Corre o comando:

   ```bash
   pokedex-menu
   ```

   O que deves ver: o menu do treinador, com as seis linhas das opções. A opção 1 mostra o Ash do início, com a vida 90 e 110, porque apagaste o `equipa.json` no fim da fase 11. Sai com a opção 0.

5. Desativa o ambiente e experimenta outra vez:

   ```bash
   deactivate
   pokedex-menu
   ```

   O que deves ver: o terminal volta a não conhecer o comando, e o `(.venv)` sai do início da linha. O comando está dentro da `.venv`, e só existe com o ambiente ativo. Ativa outra vez o ambiente, com o comando do passo 2 da fase 1.

### Paragem 16

Com o ambiente ativo, o comando `pokedex-menu` abre o menu. Para conferires o teu `pyproject.toml`, compara-o com o da [pasta 07 dos exemplos](../../exemplos/python-avancado/pokemon/07-pacotes-e-serializacao/pyproject.toml).

Pensa antes de continuares: se correres o `pokedex-menu` na pasta de cima e guardares a equipa, onde fica o `equipa.json`? A resposta: na pasta de cima. O comando corre o mesmo `main`, e o `Path("equipa.json")` conta a partir da pasta do terminal.

## Se alguma coisa falhar

1. Estás na pasta certa? Escreve `pwd` no terminal, ou `cd` na linha de comandos clássica do Windows, e confirma que o caminho acaba em `ginasio-em-pacote`. Os comandos do laboratório correm-se a partir da pasta do projeto, e não de dentro da `pokedex` ou da `testes`, a não ser quando o passo manda mudar de pasta.
2. O ambiente está ativo? O início da linha do terminal tem de mostrar `(.venv)`. Num terminal novo, ativa-o outra vez, com o comando do passo 2 da fase 1.
3. Guardaste o ficheiro antes de correres? O Python lê os ficheiros como estão no disco.
4. Os nomes estão certos? O `__init__.py` e o `__main__.py` têm dois traços antes e dois depois do nome, e a pasta chama-se `pokedex`, sem acento nem maiúsculas.
5. Um ficheiro ficou diferente do que devia, e não encontras porquê? A [pasta 07 dos exemplos](../../exemplos/python-avancado/pokemon/07-pacotes-e-serializacao/) tem cada ficheiro como fica no fim do laboratório. Compara o teu com o de lá.
6. Faltaste a uma aula, ou queres recomeçar numa fase a meio? Faz [Preparar o projeto](#preparar-o-projeto) e a fase 1, e depois, conforme a fase em que continuas:
   - fases 2 a 7: faz as fases desde a 2, que são curtas;
   - fases 8 a 16: apaga da pasta do projeto os seis ficheiros da preparação, e copia da pasta 07 dos exemplos os ficheiros da lista seguinte. Depois, faz a fase indicada, e continua a partir dela.

   | Continuas na fase | Copias da pasta 07 | E fazes |
   | --- | --- | --- |
   | 8 a 10 | Em `pokedex`, o `__init__.py`, o `__main__.py`, o `anunciadores.py`, o `erros.py`, o `ginasio.py` e o `pokemon.py`. Em `testes`, o `test_ginasio.py` e o `test_pokemon.py` | A fase 7, desde o passo 1 |
   | 11 | O mesmo, e também o `persistencia.py` e o `testes/test_persistencia.py` | A fase 11 |
   | 12 a 14 | O mesmo, e também o `menu.py` | A fase 12, desde o passo 1 |
   | 15 e 16 | As pastas `pokedex` e `testes` inteiras | A fase 15 |

   Os ficheiros da pasta 07 já têm o que as fases seguintes acrescentam, como o `DadosInvalidos` ou o `curar`. Quando um passo manda acrescentar uma coisa que já lá está, passa ao seguinte.

### `No module named pytest`

O pytest não está instalado no ambiente que está ativo, ou o ambiente não está ativo. Confirma o `(.venv)` e instala o pytest como no passo 4 da fase 1.

### O PowerShell recusa o `Activate.ps1`

A mensagem diz que o ficheiro `cannot be loaded because running scripts is disabled on this system`: o Windows não deixa correr scripts do PowerShell. Não mudes as definições do computador. Abre um terminal da linha de comandos clássica: no VS Code, na seta ao lado do `+` do terminal, escolhe Command Prompt. Lá, ativa o ambiente com `.venv\Scripts\activate.bat`. Se não conseguires, fala com o professor.

### `error: externally-managed-environment`, ao instalar

O ambiente não está ativo, e o `pip` tentou instalar no Python do sistema, que não o deixa. Ativa o ambiente e instala outra vez.

### `ModuleNotFoundError: No module named 'pokemon'`, `'erros'` ou `'ginasio'`

Um ficheiro ainda importa um módulo pelo nome antigo. Dentro da pasta `pokedex`, os imports de outro módulo do pacote levam o ponto, como `from .erros import`. Nos testes, levam o nome do pacote, como `from pokedex.erros import`. A linha de cima da mensagem diz o ficheiro e a linha.

### `ModuleNotFoundError: No module named 'pokedex'`

O terminal não está na pasta do projeto, ou correste os testes com o comando `pytest` sozinho. Corre os testes com `python -m pytest`, a partir da pasta do projeto, e os módulos com `python -m pokedex...`, também a partir dela.

### `ImportError: attempted relative import with no known parent package`

Correste um módulo do pacote pelo caminho do ficheiro, como `python pokedex/menu.py`, ou com o botão de correr do VS Code. Corre-o pelo nome, com o `-m`, a partir da pasta do projeto: `python -m pokedex.menu`.

### `ImportError: cannot import name 'DadosInvalidos'`

O ficheiro que importa a exceção corre antes de ela existir no `erros.py`. Confirma o passo 1 da fase 9: a classe `DadosInvalidos` está no fim do `pokedex/erros.py`. A mesma mensagem com outro nome, como `curar_equipa` ou `guardar_treinador`, tem a mesma causa: falta o passo que acrescenta esse nome.

### `NameError: name 'Treinador' is not defined`, só num Python antigo

Falta o import de um nome que o ficheiro usa nas anotações de tipo, como em `treinador: Treinador` ou `-> Ginasio`. O Python 3.9 lê as anotações quando chega ao `def`, e rebenta logo. O Python 3.14 só as lê quando alguém as pede, e não dá erro nenhum. Confirma os imports com os do passo onde estás: um nome que aparece numa anotação também tem de ser importado.

### `No module named 'tkinter'` ou `No module named '_tkinter'`

O teu Python foi instalado sem o tkinter. No Windows, o instalador do python.org tem a opção "tcl/tk and IDLE", que tem de estar escolhida. Fala com o professor antes de instalares outra vez o Python num computador da escola.

### `Could not find a version that satisfies the requirement setuptools>=64`, ao instalar

O `pip` não chegou à internet para descarregar o setuptools. Confirma a ligação e instala outra vez.

### O comando `pokedex-menu` não existe

O ambiente não está ativo, ou o pacote foi instalado antes de o `pyproject.toml` ter a secção `[project.scripts]`. Ativa o ambiente e instala outra vez, com `python -m pip install .`.

## Desafios

1. Dois testes que faltam. A verificação recusa uma vida `true` e uma planta sem regeneração, mas nenhum teste o confirma. Acrescenta ao `testes/test_persistencia.py` um teste para cada caso. Depois, troca o `type(valor) is int` da `e_inteiro` por `isinstance(valor, int)` e confirma que só o teste do `true` falha. Volta a pôr o `type(valor) is int`.

2. Libertar um Pokémon, nas duas interfaces. O treinador ganha o método `libertar(nome)`, que tira da equipa o Pokémon com esse nome. Recusa, com uma exceção nova do ginásio, libertar o último Pokémon da equipa e um nome que não está nela, e a equipa fica como estava. Escreve os testes da regra e acrescenta a opção 6 ao menu e um botão "Libertar" à janela, que liberta o Pokémon escolhido na lista. Pista: o `self.lista.curselection()` devolve as posições escolhidas na lista, e a posição de um Pokémon na lista é a mesma que ele tem na equipa.

3. Um comando para a janela. Acrescenta ao `pyproject.toml` um segundo comando, `pokedex-janela`, que abre a janela, e instala outra vez o pacote.

4. O README do projeto. Escreve um `README.md` na pasta do projeto, para quem nunca viu o `pokedex`. Diz o que o pacote faz, como se instala num ambiente virtual novo, nos três sistemas, e como se correm os testes, o menu e a janela. Confirma as instruções seguindo-as, à letra, numa cópia da pasta sem a `.venv`.

5. Uma wheel para levar. Faz a wheel do pacote, com o `build`, e instala-a num ambiente virtual novo, noutra pasta, onde o `pokedex-menu` passa a existir. Os comandos estão em [Um pacote para levar](07-pacotes-e-serializacao.md#um-pacote-para-levar).

## Antes de terminares

- [ ] A pasta `ginasio-em-pacote` tem a pasta `pokedex`, com os nove ficheiros, a pasta `testes`, com os três, e o `pyproject.toml`, como em [O que vais construir](#o-que-vais-construir). O `cliente.py` já não existe.
- [ ] Com o ambiente ativo, `python -m pytest` diz `31 passed`.
- [ ] O `python -m pokedex` mostra a demonstração dos combates, com as linhas do registo a começar por `[INFO] pokedex.ginasio`.
- [ ] O `pokedex-menu` abre o menu, e as cinco opções funcionam.
- [ ] O `python -m pokedex.janela` abre a janela, e os três botões funcionam, com as recusas na etiqueta das mensagens.
- [ ] Entregaste ao professor a pasta do projeto sem a `.venv`, a `build`, a `dist` e a `pokedex.egg-info`, que se refazem com os comandos do laboratório, conforme ele indicar.

![Rodapé](../../imagens/rodape.png)
