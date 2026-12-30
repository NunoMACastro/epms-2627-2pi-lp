![Cabeçalho](../../imagens/cabecalho.png)

# Pacotes, serialização e distribuição

Neste guia, o ginásio Pokémon passa a ser um pacote, o `pokedex`, que se instala com o `pip` num ambiente virtual e se corre com um comando. A equipa do treinador passa a ser guardada num ficheiro JSON e carregada outra vez, com cada dado verificado. E o mesmo pacote ganha duas interfaces: um menu no terminal e uma janela.

Este guia usa os módulos e o JSON do 10.º ano, uma função como valor, as exceções do ginásio, as fixtures e o treinador percorrido com `for`. Rever: [Uma função é um valor](../03-objetos-e-composicao.md#uma-função-é-um-valor), [As exceções do ginásio](../04-excecoes-depuracao-e-logging.md#as-exceções-do-ginásio), [Uma fixture prepara o que vários testes repetem](../05-testes-com-pytest.md#uma-fixture-prepara-o-que-vários-testes-repetem) e [Um objeto que se percorre com for](06-iteracao-e-geradores.md#um-objeto-que-se-percorre-com-for). Para praticar: [laboratório](07-pacotes-e-serializacao-laboratorio.md) e [ficha de exercícios](07-pacotes-e-serializacao-exercicios.md).

## Neste guia

1. [Parte 1: Um ambiente para o projeto](#parte-1-um-ambiente-para-o-projeto)
2. [Parte 2: Do ficheiro ao pacote](#parte-2-do-ficheiro-ao-pacote)
3. [Parte 3: Guardar e carregar em JSON](#parte-3-guardar-e-carregar-em-json)
4. [Parte 4: Duas interfaces sobre as mesmas classes](#parte-4-duas-interfaces-sobre-as-mesmas-classes)
5. [Parte 5: Instalar e distribuir](#parte-5-instalar-e-distribuir)
6. [Exemplo guiado: o centro Pokémon nas duas interfaces](#exemplo-guiado-o-centro-pokémon-nas-duas-interfaces)

## Parte 1: Um ambiente para o projeto

### Um ambiente virtual isola as dependências

No tema 05, instalaste o pytest com `python3 -m pip install pytest`. Ficou no Python do computador, para todos os programas. Se um projeto precisar de uma versão do pytest e outro de outra, um deles fica mal servido. E ninguém sabe ao certo do que precisa o teu projeto: só sabe o que tens instalado.

Uma **dependência** é uma biblioteca que o projeto usa e que não vem com o Python, como o pytest. Um **ambiente virtual** é uma pasta dentro do projeto com um Python só para ele. Usa a biblioteca do Python do computador, mas as dependências que lá instalas ficam só nessa pasta.

O ambiente cria-se uma vez por projeto, ativa-se em cada terminal novo, e as dependências instalam-se com ele ativo. O nome da pasta é, por hábito, `.venv`, do inglês "virtual environment". Na pasta do projeto, o primeiro comando cria o ambiente, e o segundo ativa-o, em macOS e em Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

No Windows, o primeiro comando é `py -m venv .venv`. O segundo depende do terminal: no PowerShell, o terminal que o VS Code abre no Windows, é `.venv\Scripts\Activate.ps1`; na linha de comandos clássica, é `.venv\Scripts\activate.bat`.

Com o ambiente ativo, o início da linha do terminal mostra `(.venv)`. A partir daí, o comando `python` é o Python do ambiente, em todos os sistemas, e é por isso que o resto deste guia escreve `python` e não `python3`. O comando `deactivate` desativa o ambiente. O mesmo comando faz coisas diferentes, conforme o ambiente está ativo ou não:

| Escreves | Com o ambiente ativo | Sem ele |
| --- | --- | --- |
| `python` | O Python da `.venv` | Outro Python, ou nenhum |
| `python -m pip install pytest` | Fica só na `.venv` | Fica no Python do computador, ou é recusado; sem `python`, dá `command not found` |
| `python -m pytest` | Usa o pytest da `.venv` | Usa o do computador, se lá estiver; sem `python`, dá `command not found` |

Um ambiente acabado de criar não tem quase nada. O pytest que instalaste no tema 05 não está lá, e é isso que se quer:

```bash
python -m pytest
```

```text
/Users/.../.venv/bin/python: No module named pytest
```

O caminho do início é o do Python do ambiente, dentro da pasta `.venv`, e no Windows acaba em `python.exe`. Instala-se o pytest nesse Python, e só nele, com o mesmo comando do tema 05, agora com o ambiente ativo:

```bash
python -m pip install pytest
```

Perto do fim aparece `Successfully installed`, "instalado com sucesso", com os nomes e as versões do pytest e das bibliotecas de que ele precisa. Depois dela pode vir um aviso sobre uma versão nova do `pip`, que não é um erro.

```mermaid
flowchart LR
    computador["Python do computador, com a biblioteca do Python"] -->|"python3 -m venv .venv"| ambiente["Pasta .venv do projeto"]
    ambiente --> pytest["pytest, instalado com o ambiente ativo"]
    ambiente --> pokedex["pokedex, o pacote do projeto, quando o instalares"]
```

O diagrama mostra o ambiente a nascer do Python do computador. O que se instala com o ambiente ativo fica dentro da pasta `.venv`, e os outros projetos não o veem.

A pasta `.venv` não se entrega nem vai para o Git: tem os caminhos do teu computador, e refaz-se noutro com os mesmos comandos. Num repositório, escreve-se `.venv/` no ficheiro `.gitignore`.

<details>
<summary>Para ires mais longe: a lista das dependências num ficheiro</summary>

Para outra pessoa refazer o ambiente com as mesmas versões, o projeto guarda a lista das dependências. Uma forma habitual é o ficheiro `requirements.txt`, que o `pip` escreve e lê:

```bash
python -m pip freeze > requirements.txt
python -m pip install -r requirements.txt
```

O primeiro comando escreve, no ficheiro, uma linha por biblioteca instalada no ambiente, com a versão, como `pytest==9.2.0`. O segundo, corrido noutro ambiente, instala essas versões.

</details>

## Parte 2: Do ficheiro ao pacote

Os exemplos desta parte e das seguintes são da pasta [07-pacotes-e-serializacao](../../exemplos/python-avancado/pokemon/07-pacotes-e-serializacao/) dos exemplos. Para os experimentares, copia-a para fora da pasta do repositório dos alunos, cria lá o ambiente e instala o pytest, como na parte 1. Os programas deste guia guardam-se nessa pasta, ao lado da `pokedex`, e os comandos correm-se a partir dela, com o ambiente ativo.

### Um pacote é uma pasta com um `__init__.py`

Até ao tema 06, o ginásio eram seis ficheiros soltos numa pasta: quatro de código e dois de testes. Um programa que quisesse usar o ginásio tinha de saber que ficheiros eram dele. E nomes como `erros.py` são tão gerais que outro projeto pode ter um ficheiro com o mesmo nome.

Um **pacote** é uma pasta de módulos que se importa por um nome. Cada ficheiro `.py` lá dentro continua a ser um módulo, como no 10.º ano, com um nome composto. O `pokemon.py` da pasta `pokedex` é o módulo `pokedex.pokemon`. O nome do pacote vem dos jogos, em que a Pokédex é o aparelho que guarda os dados dos Pokémon.

A pasta do pacote tem um ficheiro com o nome `__init__.py`, com dois traços antes e dois depois. Pode ter só uma docstring: é a presença dele que diz ao Python, e a quem lê, que a pasta é um pacote. O projeto do tema 07 fica assim:

```text
07-pacotes-e-serializacao/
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

De fora do pacote, um módulo importa-se pelo nome composto. É o que fazem os testes:

```python
from pokedex.pokemon import PokemonAgua, PokemonFogo, PokemonPlanta
```

O Python procura a pasta `pokedex` num de três sítios, conforme a forma de correr. Com o `-m` ou o `-c`, procura na pasta do terminal; com `python ficheiro.py`, na pasta do ficheiro; e, depois de um `pip install`, também na pasta das bibliotecas do ambiente. Com o terminal na pasta do projeto, este comando funciona, e escreve `150`:

```bash
python -c "from pokedex.pokemon import VIDA_MAXIMA; print(VIDA_MAXIMA)"
```

O `-c` corre o código que vem entre aspas, como se fosse um programa de uma linha. Na pasta de cima, o mesmo comando acaba em `ModuleNotFoundError: No module named 'pokedex'`, porque aí não há nenhuma pasta `pokedex`.

```mermaid
flowchart LR
    m["python -m ... ou python -c ..."] --> terminal["a pasta do terminal"]
    f["python ficheiro.py"] --> pasta["a pasta do ficheiro"]
    i["depois de python -m pip install ."] --> site[".venv: a pasta site-packages"]
    terminal --> pk(["pokedex"])
    pasta --> pk
    site --> pk
```

O diagrama mostra os três sítios onde o Python encontra o `pokedex`. Os dois primeiros dependem de onde corres o programa; o terceiro só existe depois de instalares o pacote, e serve em qualquer pasta, com o ambiente ativo.

<details>
<summary>Para ires mais longe: uma pasta sem o __init__.py</summary>

Desde o Python 3.3, uma pasta sem o `__init__.py` também se importa, como um pacote "de espaço de nomes", em inglês namespace package. Serve para juntar, com o mesmo nome, pastas que estão em sítios diferentes. Para um projeto como o `pokedex`, o `__init__.py` deixa claro que a pasta é um pacote, e é o sítio onde se escolhe o que o pacote mostra. Um sinal de que ele falta, ou tem o nome mal escrito, é um erro que diz `(unknown location)`, "localização desconhecida", ao importar do pacote.

</details>

### Dentro do pacote, os imports levam um ponto

O `ginasio.py` do tema 06 começava por `from erros import EquipaCheia, SemPokemonComVida`. Dentro do pacote, essa linha falha: o Python procura um módulo `erros` fora do pacote, na pasta onde o programa corre, e não o encontra.

```text
ModuleNotFoundError: No module named 'erros'
```

Um **import relativo** importa um módulo do mesmo pacote, com um ponto antes do nome. O ponto quer dizer "deste pacote", e por isso `.erros` é o `pokedex/erros.py`, sem ser preciso escrever o nome do pacote.

A regra é esta: dentro do pacote, os imports de outro módulo do pacote levam o ponto; fora dele, como nos testes, levam o nome do pacote. O `ginasio.py` do tema 07 importa assim:

```python
# Dentro do pacote, o ponto quer dizer "deste pacote": .erros é o pokedex/erros.py.
from .erros import EquipaCheia, SemPokemonComVida
from .pokemon import Pokemon
```

Os imports da biblioteca do Python, como `import logging`, não mudam, porque esses módulos não são do pacote.

<details>
<summary>Para ires mais longe: o nome completo também serve</summary>

Dentro do pacote, `from pokedex.erros import EquipaCheia` também funciona, desde que o pacote se encontre. O ponto tem uma vantagem: se o pacote mudar de nome, os imports de dentro não mudam. Há também os dois pontos, `..`, que querem dizer "do pacote de cima", para pacotes dentro de pacotes, que o `pokedex` não tem.

</details>

### O `__init__.py` junta as classes principais

Com o pacote, quem usa as classes tem de saber em que módulo está cada uma: `from pokedex.ginasio import Treinador`, `from pokedex.pokemon import PokemonFogo`, `from pokedex.erros import EquipaCheia`. São três linhas, e quem as escreve precisa de conhecer os ficheiros por dentro.

O `__init__.py` corre na primeira vez que um programa importa o pacote, ou qualquer módulo dele. O que ele importa fica disponível com o nome do pacote. O do tema 07 junta as classes principais:

```python
"""O pacote pokedex: o ginásio Pokémon das aulas de Python avançado, num pacote.

Uma pasta com um __init__.py é um pacote: os ficheiros dela importam-se como
pokedex.ginasio ou pokedex.pokemon. Este ficheiro corre na primeira vez que
alguém importa o pacote, e junta aqui as classes principais, para quem usa o
pacote as importar sem saber em que ficheiro estão:

    from pokedex import Treinador, PokemonFogo
"""

from .erros import DadosInvalidos, EquipaCheia, ErroDoGinasio, SemPokemonComVida
from .ginasio import Combate, Ginasio, Lider, Treinador
from .pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta
```

Com ele, uma só linha chega: `from pokedex import Treinador, PokemonFogo`. O comando seguinte importa o `Treinador` dessa forma e escreve-o:

```bash
python -c "from pokedex import Treinador; print(Treinador)"
```

Que nome aparece dentro de `<class ...>`, o do pacote ou o do módulo?

```text
<class 'pokedex.ginasio.Treinador'>
```

O do módulo. A classe continua a viver no `pokedex/ginasio.py`: o `__init__.py` só deixa importá-la também pelo nome do pacote. Os módulos que só o pacote usa por dentro, como o `persistencia.py`, não precisam de entrar no `__init__.py`, e importam-se pelo nome composto. As formas de importar, lado a lado:

| Quem importa | O que importa | A linha |
| --- | --- | --- |
| O `pokedex/ginasio.py`, de dentro do pacote | Uma classe de um módulo vizinho | `from .erros import EquipaCheia` |
| O `testes/test_ginasio.py`, de fora | Uma classe de um módulo do pacote | `from pokedex.erros import EquipaCheia` |
| Um programa qualquer, de fora | Uma classe que o `__init__.py` junta | `from pokedex import Treinador` |
| Todos | A biblioteca do Python | `import logging` |

### O `__main__.py` é o programa do pacote

Até ao tema 06, a demonstração dos combates estava no fim do `ginasio.py`, debaixo do `if __name__ == "__main__":`, e corria com `python3 ginasio.py`. No pacote, o `ginasio.py` é importado por outros módulos, e não é o sítio certo para um programa.

Um pacote tem um sítio próprio para o seu programa: o ficheiro `__main__.py`. O comando `python -m pokedex`, com o nome do pacote, corre esse ficheiro. Os outros módulos do pacote só definem classes e funções, e não correm nada quando se importam.

O `__main__.py` do tema 07 começa pela docstring e pelos imports relativos:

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

A seguir vêm as linhas da demonstração, como estavam no fim do `ginasio.py`, sem o `if __name__ == "__main__":` e sem os quatro espaços. O `__main__.py` não é importado por ninguém, e só corre com o `python -m pokedex`. A docstring escreve `python3`, que é o mesmo comando fora do ambiente. A saída é a do tema 06, com uma diferença: as linhas do registo, que diziam `__main__`, dizem agora `pokedex.ginasio`.

```text
[INFO] pokedex.ginasio: Combate em Cerulean: Ash com Charmander contra Misty com Starmie.
[INFO] pokedex.ginasio: Fim do combate em Cerulean: venceu Misty.
[INFO] pokedex.ginasio: Combate em Cerulean: Ash com Bulbasaur contra Misty com Starmie.
[INFO] pokedex.ginasio: Fim do combate em Cerulean: venceu Ash.
[WARNING] pokedex.ginasio: Combate recusado em Cerulean: Ash contra Misty, sem Pokémon com vida.
```

O logger do ginásio tem o nome do módulo, o `__name__`, e o `ginasio.py` já não corre como programa: é importado com o nome composto.

<details>
<summary>Para ires mais longe: o aviso de quem deixa o programa no módulo</summary>

Com a demonstração no `ginasio.py`, o comando era `python -m pokedex.ginasio`. O `__init__.py` importa o `ginasio.py` antes de ele correr como programa, e o Python avisa:

```text
<frozen runpy>:130: RuntimeWarning: 'pokedex.ginasio' found in sys.modules after import of package 'pokedex', but prior to execution of 'pokedex.ginasio'; this may result in unpredictable behaviour
```

A mensagem diz que o módulo já tinha sido importado, com o pacote, antes de correr como programa. O mesmo ficheiro ficava duas vezes na memória, uma como `pokedex.ginasio` e outra como `__main__`, e as classes de um não seriam as do outro.

O `menu.py` e o `janela.py`, da parte 4, também correm com o `-m`, e não dão o aviso: o `__init__.py` não os importa.

</details>

<details>
<summary>Para ires mais longe: um pacote sem o __main__.py</summary>

Sem o `__main__.py`, o `python -m pokedex` acaba em `No module named pokedex.__main__; 'pokedex' is a package and cannot be directly executed`: não há módulo `pokedex.__main__`, e um pacote não se pode correr diretamente. Os módulos dele continuam a correr-se pelo nome composto, como `python -m pokedex.menu`.

</details>

### Os testes ficam numa pasta à parte

Com o pacote, os ficheiros de testes não ficam dentro dele. O pacote é o que se instala e se dá a outras pessoas, e quem usa o ginásio não precisa dos testes. Também não devem ficar soltos ao lado do código, como no tema 05, porque o projeto já tem nove módulos.

Os testes ficam numa pasta `testes`, ao lado da pasta `pokedex`, e importam do pacote pelo nome composto, como qualquer programa de fora. Correm-se a partir da pasta do projeto, com `python -m pytest`, e o pytest encontra sozinho a pasta e os ficheiros:

```text
collected 31 items

testes/test_ginasio.py ..........                                        [ 32%]
testes/test_persistencia.py ......                                       [ 51%]
testes/test_pokemon.py ...............                                   [100%]

============================== 31 passed in 0.03s ==============================
```

Cada linha começa pelo caminho do ficheiro, com a pasta. O `-m` tem aqui um papel que não se via no tema 05: junta a pasta onde o terminal está aos sítios onde o Python procura módulos. É assim que os testes encontram o `pokedex`.

Com o comando `pytest` sozinho, ou com o terminal dentro da pasta `testes`, a pasta do projeto não entra, e cada ficheiro de testes acaba em `ModuleNotFoundError: No module named 'pokedex'`. A regra fica: `python -m pytest`, a partir da pasta do projeto.

## Parte 3: Guardar e carregar em JSON

### Serializar é escrever um objeto como texto

Um objeto só existe enquanto o programa corre. Quando o menu do treinador fecha, os Pokémon capturados e a vida de cada um perdem-se. No 10.º ano, guardaste listas e dicionários em JSON. O `json.dumps` faz o mesmo que o `json.dump`, mas devolve o texto, em vez de o escrever num ficheiro. Com um Pokémon, recusa:

```text
TypeError: Object of type PokemonFogo is not JSON serializable
```

A mensagem diz que um objeto da classe `PokemonFogo` não se pode escrever em JSON. O JSON só conhece textos, números, `true` e `false`, `null`, listas e dicionários, e não sabe o que é uma classe do ginásio.

**Serializar** é passar um objeto para uma forma que se guarda num ficheiro ou se envia, como um texto em JSON. Esse texto é a **representação externa** do objeto: o que fica fora do programa, e a partir do qual o objeto se pode refazer.

A regra é passar primeiro o objeto para um dicionário só com valores que o JSON conhece, com uma função por classe, e depois o dicionário para texto. Vão só os dados de que se precisa para refazer o objeto. A classe não vai: o tipo diz qual é.

```python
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

As duas funções estão no `pokedex/persistencia.py`. O treinador usa a do Pokémon para cada um da equipa, numa list comprehension que percorre o próprio treinador. O `s` do `json.dumps` é de "string", texto. Este programa serializa a Misty:

```python
"""serializar.py: um treinador passado a texto em JSON, sem ir para um ficheiro."""

import json

from pokedex import PokemonAgua, Treinador
from pokedex.persistencia import treinador_para_dicionario

misty = Treinador.com_equipa("Misty", [PokemonAgua("Starmie", 120, 35)])
dados = treinador_para_dicionario(misty)
print(dados)
print(json.dumps(dados))
print(json.dumps(dados, ensure_ascii=False, indent=2))
```

```text
{'nome': 'Misty', 'equipa': [{'nome': 'Starmie', 'tipo': 'Água', 'vida': 120, 'ataque': 35}]}
{"nome": "Misty", "equipa": [{"nome": "Starmie", "tipo": "\u00c1gua", "vida": 120, "ataque": 35}]}
{
  "nome": "Misty",
  "equipa": [
    {
      "nome": "Starmie",
      "tipo": "Água",
      "vida": 120,
      "ataque": 35
    }
  ]
}
```

A primeira linha é o dicionário, como o Python o mostra, com plicas. A segunda já é texto em JSON, com aspas, e o "Á" escrito como `\u00c1`, o código dele. Na terceira, o `ensure_ascii=False` deixa o acento como está, e o `indent=2` parte o texto em linhas, com dois espaços por nível, para se ler o ficheiro num editor. São os dois argumentos do `json.dump` do 10.º ano.

### Um caminho é um objeto `Path`

Para guardar o texto, falta dizer onde. Um caminho escrito como texto, como `"dados/equipa.json"`, muda de sistema para sistema: o Windows separa as pastas com `\`, e o macOS e o Linux com `/`. E, para saber se o ficheiro existe ou para o ler, eram precisas outras funções.

O módulo `pathlib`, da biblioteca do Python, tem a classe **`Path`**: um objeto que representa um caminho e sabe fazer o que se faz com ele. Um **caminho relativo**, como `Path("equipa.json")`, conta a partir da pasta onde o terminal está quando o programa corre, e não da pasta do ficheiro `.py`.

Um `Path` escreve um texto no ficheiro com `write_text`, lê-o com `read_text`, e diz se o ficheiro existe com `exists()`. O operador `/` junta pastas e ficheiros, com o separador certo do sistema.

```python
"""caminhos.py: um caminho é um objeto, e não só um texto."""

from pathlib import Path

caminho = Path("equipa.json")
print(caminho.name, caminho.exists())
print(caminho.resolve())
pasta = Path("dados")
print(pasta / "equipa.json")
```

```text
equipa.json False
/Users/.../07-pacotes-e-serializacao/equipa.json
dados/equipa.json
```

O `name` é o nome do ficheiro, sem as pastas, e o `exists()` dá `False` porque o ficheiro ainda não existe. O `resolve()` dá o caminho completo, a partir da raiz do disco, e mostra que o caminho relativo conta a partir da pasta do terminal. No Windows, a última linha é `dados\equipa.json`.

O mesmo programa, com o mesmo `Path("equipa.json")`, chega a ficheiros diferentes conforme a pasta onde o terminal está:

| Pasta do terminal | Comando | O ficheiro |
| --- | --- | --- |
| A do projeto | `python caminhos.py` | `equipa.json`, na pasta do projeto |
| A `pokedex`, dentro dela | `python ../caminhos.py` | `equipa.json`, dentro da pasta `pokedex` |

No Windows, o segundo comando é `python ..\caminhos.py`.

Com o `Path`, guardar um treinador são duas linhas:

```python
def guardar_treinador(treinador: Treinador, caminho: Path) -> None:
    """Grava o treinador e a equipa no ficheiro do caminho, em JSON."""
    # O ensure_ascii=False deixa o "Água" escrito com acento, e o indent=2
    # parte o texto em linhas, para se ler o ficheiro num editor.
    texto = json.dumps(treinador_para_dicionario(treinador), ensure_ascii=False, indent=2)
    caminho.write_text(texto, encoding="utf-8")
```

O `encoding="utf-8"` faz o que fazia no `open` do 10.º ano: escreve os acentos da mesma forma em todos os sistemas.

### Desserializar é reconstruir e verificar

O `json.loads` faz o caminho de volta: lê o JSON de um texto. Dá dicionários, e não Pokémon, porque só conhece os tipos do JSON. E o ficheiro é um texto que qualquer pessoa pode abrir e mudar num editor. Se alguém escrever `"vida": "90"`, com aspas, e o programa criar o Charmander com esse texto, o erro só rebenta no set da vida, longe da causa:

```text
TypeError: '<' not supported between instances of 'str' and 'int'
```

A mensagem diz que o `<` não compara um texto com um número. Vem da linha `if valor < VIDA_MINIMA:`, e não diz que o problema está no ficheiro.

**Desserializar** é o caminho de volta: refazer o objeto a partir da representação externa. Como o texto vem de fora, nada se aceita sem ser verificado.

A regra tem três passos. Primeiro, o texto passa a dicionários com o `json.loads`, e um texto que não é JSON é recusado. Depois, verifica-se cada campo: se existe e se tem o tipo certo. Por fim, o objeto cria-se com a classe do tipo, pelos construtores e pelos métodos de sempre, para as regras do jogo se aplicarem. Um ficheiro com problemas lança a `DadosInvalidos`, uma exceção nova do `erros.py`, filha da `ErroDoGinasio`, com uma mensagem que diz o que está mal.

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

Lê-se de cima para baixo, como uma lista de perguntas, e cada uma pode recusar. A ordem conta: só depois de saber que os dados são um dicionário se pode perguntar pelos campos, e só depois de saber que existem se podem ler. No fim, a planta trata-se à parte, porque tem o campo da regeneração. O `CLASSES_POR_TIPO` é um dicionário, no início do ficheiro, que liga o tipo à classe: `{"Fogo": PokemonFogo, "Água": PokemonAgua}`. Uma classe é um valor, como uma função, e por isso `CLASSES_POR_TIPO[tipo](nome, vida, ataque)` cria um Pokémon da classe certa. Um tipo que não está no dicionário, como "Pedra", fica um Pokémon da classe-mãe.

A pergunta da vida e do ataque usa a função `e_inteiro`, que devolve `type(valor) is int`, e não o `isinstance` do tema 04. Em Python, o `True` e o `False` também são inteiros, e `isinstance(True, int)` dá `True`. Um ficheiro com `"vida": true` passava, e o Charmander ficava com 1 de vida. O `type(valor) is int` compara a classe exata, e deixa-os de fora.

O treinador verifica-se da mesma maneira, e cada Pokémon entra na equipa pelo `com_equipa`, que chama o `capturar`. Um ficheiro com sete Pokémon é recusado com a `EquipaCheia`, como no jogo. No `carregar_treinador`, o erro do `json.loads` passa a `DadosInvalidos`, para quem chama só ter de apanhar uma exceção do ginásio:

```python
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except json.JSONDecodeError as erro:
        raise DadosInvalidos(f"O ficheiro {caminho.name} não é JSON válido: {erro.msg}, na linha {erro.lineno}.")
    return treinador_de_dicionario(dados)
```

O `JSONDecodeError` é a exceção do `json.loads` para um texto que não é JSON. Guarda a mensagem do problema, em `msg`, e o número da linha, em `lineno`. A tabela mostra o que acontece a alguns ficheiros com problemas:

| O que o ficheiro tem | O que acontece |
| --- | --- |
| `"vida": "90"`, com aspas | `DadosInvalidos`: "A vida e o ataque de Charmander são números inteiros." |
| `"vida": true` | A mesma recusa, por causa do `type(valor) is int` |
| Um Pokémon sem o campo `ataque` | `DadosInvalidos`: "Falta o campo ataque num Pokémon do ficheiro." |
| Uma vírgula a menos no fim da linha 5 | `DadosInvalidos`: "O ficheiro equipa.json não é JSON válido: Expecting ',' delimiter, na linha 6." |
| `"vida": 500` | Aceite: o set da vida corrige-a para 150, como na criação |
| Sete Pokémon na equipa | `EquipaCheia`: "Brock já tem 6 Pokémon e não pode capturar Geodude 7." |

A mensagem da vírgula vem do módulo `json`, em inglês: "esperava-se uma vírgula". Aponta a linha 6, a seguinte, porque é aí que o `json.loads` dá pela falta.

```mermaid
flowchart LR
    objeto["Treinador, na memória"] -->|"treinador_para_dicionario"| dic1["dicionário"]
    dic1 -->|"json.dumps"| texto1["texto em JSON"]
    texto1 -->|"write_text"| ficheiro[("equipa.json")]
    ficheiro -->|"read_text"| texto2["texto em JSON"]
    texto2 -->|"json.loads"| dic2["dicionário"]
    dic2 -->|"treinador_de_dicionario, com verificação"| objeto2["Treinador, na memória"]
```

O diagrama lê-se da esquerda para a direita: primeiro a ida, do objeto ao ficheiro, e depois a volta, do ficheiro a um objeto novo. Na volta, o passo que refaz o objeto é também o que verifica os dados.

### Testar a ida e volta numa pasta temporária

Um teste do `guardar_treinador` tem de escrever um ficheiro. Se o escrever na pasta do projeto, pode apagar o `equipa.json` que lá tens. E um teste deixava o ficheiro para o seguinte, quando cada teste deve começar do zero, como no tema 05.

O pytest tem uma fixture que já vem com ele, a **`tmp_path`**: dá a cada teste que a pede uma pasta nova e vazia, como um `Path`. O teste mais importante da persistência é o da **ida e volta**: guardar um objeto, carregá-lo outra vez e confirmar que se obtém o mesmo.

O teste recebe a `tmp_path` como parâmetro, como recebia a `cerulean` do tema 05, e junta-lhe o nome do ficheiro com o `/`:

```python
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

A ação são duas linhas, guardar e carregar, porque a ida e volta é o comportamento que se testa. Os quatro `assert` confirmam o que podia perder-se pelo caminho: o nome, a classe de cada Pokémon, os números e a regeneração da planta. O `Treinador` não é uma dataclass, e por isso não se compara com `==`.

Os testes das recusas escrevem eles próprios o ficheiro com problemas, com o `write_text`, e confirmam a exceção com o `pytest.raises`:

```python
def test_uma_vida_em_texto_e_recusada(tmp_path):
    """A vida "90", entre aspas, é um texto, e não se aceita."""
    caminho = tmp_path / "equipa.json"
    caminho.write_text('{"nome": "Ash", "equipa": [{"nome": "Charmander", "tipo": "Fogo", "vida": "90", "ataque": 40}]}',
                       encoding="utf-8")

    with pytest.raises(DadosInvalidos):
        carregar_treinador(caminho)
```

O `testes/test_persistencia.py` tem seis testes destes: a ida e volta, o texto do ficheiro guardado, e quatro recusas. Com os 25 dos outros dois ficheiros, `python -m pytest` diz `31 passed`.

## Parte 4: Duas interfaces sobre as mesmas classes

### O menu só pergunta e mostra

O ginásio tinha uma demonstração, que corre sempre igual. Um programa para um jogador pergunta-lhe o que quer fazer. Ao escrevê-lo, a tentação é pôr lá as regras: no menu, um `if len(treinador.equipa) >= 6:` antes de capturar. Quando a janela precisasse da mesma regra, ficava escrita duas vezes, e um dia as duas deixavam de concordar.

Uma **interface** é a parte do programa que fala com o utilizador: pergunta, mostra e recebe o que ele escolhe. O **domínio** são as classes que guardam as regras do jogo: o `Pokemon`, o `Treinador`, o `Ginasio` e as exceções.

A regra é esta: cada opção do menu chama um método do domínio, e a recusa chega ao menu como uma exceção, de que ele só mostra a mensagem. No menu fica só o que é dele: ler o que o jogador escreve e pedir outra vez um número que não é número. O ciclo principal do `pokedex/menu.py` é este:

```python
    while True:
        print(OPCOES)
        opcao = input("Escolhe uma opção: ").strip()
        # Cada opção chama um método das classes; uma recusa do jogo chega aqui
        # como exceção, e o menu só tem de mostrar a mensagem.
        try:
            if opcao == "1":
                mostrar_equipa(treinador)
            elif opcao == "2":
                capturar(treinador)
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

Começa-se a ler pelo `try`: cada `elif` é uma opção, com uma ou duas linhas que chamam o domínio e mostram o resultado. O único `except` apanha qualquer recusa do ginásio, porque todas são filhas da `ErroDoGinasio`. Antes do ciclo, o `main` carrega o treinador do `equipa.json`, ou cria o Ash, se o ficheiro não existir. O menu corre com `python -m pokedex.menu`, e a opção 4 e depois a 1 mostram isto:

```text
Escolhe uma opção: 4
A equipa está curada.

1. Ver a equipa
2. Capturar um Pokémon
3. Desafiar o ginásio de Cerulean
4. Curar a equipa
5. Guardar a equipa
0. Sair
Escolhe uma opção: 1

Equipa de Ash:
  1. Charmander (Fogo), vida 150
  2. Bulbasaur (Planta), vida 150
```

O menu não configura o registo. Quando o ginásio recusa um combate, aparece também a linha "Combate recusado em Cerulean...", sem o nível nem o nome, como no tema 04. Rever: [Sem configuração, só aparecem os avisos e os erros](../04-excecoes-depuracao-e-logging.md#sem-configuração-só-aparecem-os-avisos-e-os-erros).

```mermaid
flowchart TB
    subgraph interfaces["Interfaces: perguntam e mostram"]
        menu["menu.py"]
        janela["janela.py"]
        demo["__main__.py"]
    end
    subgraph dominio["Domínio: as regras do jogo"]
        ginasio["ginasio.py"]
        pokemon["pokemon.py"]
        erros["erros.py"]
    end
    persistencia["persistencia.py: guardar e carregar"]
    menu --> ginasio
    menu --> persistencia
    janela --> ginasio
    janela -->|"criar_ash e criar_ginasio"| menu
    demo --> ginasio
    persistencia --> ginasio
    ginasio --> pokemon
    ginasio --> erros
```

O diagrama mostra quem usa quem no pacote. Os três programas, em cima, usam o domínio. Só o menu usa a persistência: a janela começa sempre com o Ash, com duas funções do menu, e não lê nem grava ficheiros. As setas nunca vão do domínio para as interfaces: o `ginasio.py` não sabe que existe um menu.

### Uma janela é feita de elementos

No menu, o jogador escreve números e lê linhas que sobem no terminal. Numa janela, a equipa fica sempre à vista, e cada ação é um botão. O Python traz uma biblioteca para fazer janelas, o tkinter, que se importa com `import tkinter as tk`: o `as tk` dá-lhe um nome curto.

Uma janela é feita de **elementos**, em inglês widgets. O primeiro é a própria janela, a raiz, criada com `tk.Tk()`. Os outros põem-se nela, como uma lista, `tk.Listbox`, uma etiqueta de texto, `tk.Label`, ou um botão, `tk.Button`. Cada elemento cria-se com o elemento onde fica como primeiro argumento, e só aparece depois de arrumado com o `pack()`, que o põe por baixo do anterior.

No fim, o **`mainloop`** da raiz fica à espera do que o utilizador faz na janela, como os cliques, até ela se fechar. Só depois o programa continua. Este programa mostra a equipa do Ash numa lista:

```python
"""janela_minima.py: uma janela com a equipa do Ash numa lista."""

import tkinter as tk

from pokedex import PokemonFogo, PokemonPlanta, Treinador

ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)])

raiz = tk.Tk()
raiz.title("Equipa do Ash")
lista = tk.Listbox(raiz, width=40, height=4)
lista.pack(padx=10, pady=10)
for pokemon in ash:
    # O tk.END quer dizer "no fim da lista": cada linha entra depois das outras.
    lista.insert(tk.END, f"{pokemon.nome}, vida {pokemon.vida}")
# Fica à espera do que o utilizador faz na janela, até ela se fechar.
raiz.mainloop()
print("A janela fechou.")
```

Abre uma janela com o título "Equipa do Ash" e uma lista com duas linhas, "Charmander, vida 90" e "Bulbasaur, vida 110". O `width` e o `height` da lista são a largura, em letras, e a altura, em linhas. O `padx` e o `pady` do `pack` deixam uma margem, em pontos do ecrã, à volta da lista. O terminal fica parado no `mainloop`, e "A janela fechou." só aparece quando fechas a janela.

### Um botão recebe o método, sem parênteses

Um botão tem de fazer alguma coisa quando se carrega nele, e não quando a janela se cria. O programa que cria a janela já acabou a sua parte quando chega ao `mainloop`: o clique acontece depois, quando o utilizador quiser.

Um **evento** é uma coisa que o utilizador faz na janela, como um clique ou uma tecla. O botão recebe, no argumento `command`, a função que o tkinter vai chamar em cada clique. É uma função como valor, como no tema 03: escreve-se o nome, sem parênteses, e quem a chama é o tkinter.

A regra é esta: `command=curar`, e nunca `command=curar()`. Com os parênteses, a função corria logo, ao criar o botão, e o botão recebia o que ela devolve, que é `None`. A função do botão não recebe argumentos, e, depois de mudar o domínio, volta a mostrar o que mudou.

```python
"""janela_com_botao.py: a lista da equipa e um botão que a cura."""

import tkinter as tk

from pokedex import PokemonFogo, PokemonPlanta, Treinador

ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 20, 40), PokemonPlanta("Bulbasaur", 0, 25, 20)])


def mostrar_equipa():
    """Apaga a lista e volta a escrever uma linha por Pokémon da equipa."""
    lista.delete(0, tk.END)
    for pokemon in ash:
        lista.insert(tk.END, f"{pokemon.nome}, vida {pokemon.vida}")


def curar():
    """Cura a equipa e volta a mostrá-la. É o que o botão faz, em cada clique."""
    ash.curar_equipa()
    mostrar_equipa()


raiz = tk.Tk()
raiz.title("Equipa do Ash")
lista = tk.Listbox(raiz, width=40, height=4)
lista.pack(padx=10, pady=10)
# O botão recebe a função curar, sem parênteses: o tkinter chama-a em cada clique.
tk.Button(raiz, text="Curar a equipa", command=curar).pack(pady=(0, 10))
mostrar_equipa()
raiz.mainloop()
```

A janela abre com "Charmander, vida 20" e "Bulbasaur, vida 0". Um clique no botão chama o `curar`, que pede ao treinador que cure a equipa, e a lista passa a mostrar a vida 150 nos dois. O `pady=(0, 10)` deixa margem só por baixo do botão. Com `command=curar()`, a janela já abria com os dois a 150, e o botão não fazia nada.

```mermaid
sequenceDiagram
    actor Jogador
    participant tkinter as tkinter, no mainloop
    participant Janela as função curar
    participant Treinador as Treinador
    Jogador->>tkinter: clique em "Curar a equipa"
    tkinter->>Janela: curar()
    Janela->>Treinador: curar_equipa()
    Treinador-->>Janela: a vida de cada Pokémon fica a 150
    Janela->>Janela: mostrar_equipa()
```

O diagrama segue um clique. O `mainloop` recebe o evento e chama a função do botão, que pede ao treinador a mudança e depois volta a escrever a lista.

Na janela do `pokedex`, os elementos criam-se dentro de uma classe, a `JanelaDoTreinador`, e cada botão recebe um método dela, também sem parênteses:

```python
        tk.Button(botoes, text="Capturar", command=self.capturar).pack(side="left")
        tk.Button(botoes, text="Desafiar a Misty", command=self.desafiar).pack(side="left")
        tk.Button(botoes, text="Curar a equipa", command=self.curar).pack(side="left")
```

O `self.curar`, sem parênteses, é o método `curar` preso a esta janela: quando o tkinter o chamar, o `self` é ela. O `botoes` é uma moldura, um `tk.Frame`, que junta os três botões, e o `side="left"` põe-nos lado a lado.

<details>
<summary>Para ires mais longe: um botão que precisa de um argumento</summary>

O `command` chama a função sem argumentos. Para um botão que chama `capturar_inicial("Pikachu")`, escreve-se uma [`lambda`](02-python-idiomatico-e-contratos.md#uma-lambda-é-uma-função-numa-só-expressão): `command=lambda: capturar_inicial("Pikachu")`. A `lambda` é uma função sem nome e sem parâmetros, que o botão guarda, e só quando ela é chamada, no clique, chama a outra com o argumento.

</details>

### Um formulário lê o que o utilizador escreve

Para capturar um Pokémon na janela, o jogador tem de escrever o nome e a vida, e escolher o tipo. Uma lista e um botão não chegam: é preciso onde escrever.

Um **campo**, o `tk.Entry`, é o elemento onde o utilizador escreve, e o `get()` dele devolve o texto. Para escolher entre poucos valores, há o menu de opções, o `tk.OptionMenu`. A escolha fica num `tk.StringVar`, um objeto do tkinter que guarda um texto, e o `get()` dele lê-a. O que vem de um campo é sempre texto. Um número converte-se com o `int`, e um texto que não é um número apanha-se com o `except ValueError`.

O `pack` põe os elementos por baixo uns dos outros. Num formulário, com uma etiqueta e um campo por linha, arruma melhor o `grid`, por linhas e colunas. Os dois não se misturam no mesmo elemento. Por isso, os campos ficam numa moldura, um `tk.Frame`, que usa o `grid` lá dentro.

```python
"""formulario.py: dois campos, um menu de opções e um botão que os lê."""

import tkinter as tk


def ler():
    """Lê os campos e mostra o que o utilizador escreveu e escolheu."""
    nome = campo_nome.get().strip()
    try:
        vida = int(campo_vida.get())
    except ValueError:
        mensagem.config(text="A vida é um número inteiro.")
        return
    mensagem.config(text=f"{nome}, do tipo {tipo.get()}, com {vida} de vida.")


raiz = tk.Tk()
raiz.title("Captura")

# A moldura junta os campos, arrumados em linhas e colunas pelo grid.
formulario = tk.Frame(raiz)
formulario.pack(padx=10, pady=10)
tk.Label(formulario, text="Nome").grid(row=0, column=0)
campo_nome = tk.Entry(formulario)
campo_nome.grid(row=0, column=1)
tk.Label(formulario, text="Vida").grid(row=1, column=0)
campo_vida = tk.Entry(formulario)
campo_vida.grid(row=1, column=1)

# O StringVar guarda o tipo escolhido no menu de opções, que começa em "Fogo".
tipo = tk.StringVar(value="Fogo")
tk.OptionMenu(formulario, tipo, "Fogo", "Água", "Planta").grid(row=0, column=2)

tk.Button(raiz, text="Ler", command=ler).pack()
mensagem = tk.Label(raiz, text="")
mensagem.pack(pady=10)
raiz.mainloop()
```

A linha e a coluna do `grid` contam a partir do 0: as etiquetas ficam na coluna 0, os campos na 1 e o menu de opções na 2. O `config(text=...)` muda o texto da etiqueta das mensagens. A tabela mostra o que ela diz depois de um clique em "Ler":

| Nome | Tipo | Vida | A etiqueta |
| --- | --- | --- | --- |
| Vulpix | Fogo | 70 | "Vulpix, do tipo Fogo, com 70 de vida." |
| Vulpix | Fogo | muita | "A vida é um número inteiro." |
| Vulpix | Fogo | nada escrito | "A vida é um número inteiro.", porque um texto vazio também não é um número |

Na janela do `pokedex`, os campos são quatro, e criam-se num ciclo. O dicionário `self.campos` guarda cada campo pelo nome da etiqueta, para o método da captura os encontrar:

```python
        self.campos = {}
        for linha, rotulo in enumerate(["Nome", "Vida", "Ataque", "Regeneração (plantas)"]):
            tk.Label(formulario, text=rotulo).grid(row=linha, column=0, sticky="w")
            campo = tk.Entry(formulario, width=20)
            campo.grid(row=linha, column=1)
            self.campos[rotulo] = campo
```

O `enumerate` dá o número da linha e o texto da etiqueta. O `sticky="w"` encosta a etiqueta à esquerda, a oeste ("west"). Assim, `self.campos["Vida"].get()` é o que está escrito no campo da vida.

### A janela só mostra o que o domínio decide

Com os campos lidos, falta capturar. O treinador pode recusar a captura, se a equipa estiver cheia. A tentação volta: verificar na janela, com `if len(self.treinador.equipa) >= 6:`, ou juntar o Pokémon com `self.treinador.equipa.append(pokemon)`, e a regra ficava para trás.

A janela, como o menu, é uma interface, a que também se chama camada de apresentação. Apresenta o estado do domínio e passa-lhe os pedidos do utilizador, e não decide nada sobre o jogo.

A regra tem duas partes. A janela converte o texto dos campos em números, porque isso é ler o que o utilizador escreveu, e apanha o `ValueError` de um número mal escrito. Depois, chama o método do domínio, apanha a `ErroDoGinasio` e mostra a mensagem numa etiqueta. O método `capturar` da `JanelaDoTreinador` é este:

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

O `self.tipo` é o `StringVar` do menu de opções, e a `self.mensagem` a etiqueta das mensagens. A tabela mostra o que a janela mostra em três capturas:

| O que o jogador faz | O que a etiqueta mostra |
| --- | --- |
| Vulpix, Fogo, vida 70, ataque 30 | "Ash capturou Vulpix.", e a lista ganha uma linha |
| Vulpix, Fogo, vida "muita" | "A vida, o ataque e a regeneração são números inteiros." |
| Uma captura com seis Pokémon na equipa | "Recusado: Ash já tem 6 Pokémon e não pode capturar Vulpix." |

A última mensagem foi escrita pelo `capturar` do `Treinador`, no tema 04. A janela não sabe que o limite é 6: se a regra mudar, muda só no `ginasio.py`, e o menu e a janela continuam certos.

## Parte 5: Instalar e distribuir

### O `pyproject.toml` é a ficha do pacote

O pacote só funciona a partir da pasta do projeto. Um programa noutra pasta não encontra o `pokedex`, e acaba em `ModuleNotFoundError: No module named 'pokedex'`. Para outros programas o usarem, como usam o pytest, o pacote tem de ser instalado no ambiente.

O ficheiro `pyproject.toml`, na pasta do projeto, é a ficha do pacote: diz ao `pip` como se chama, que versão é e o que tem. Esses dados chamam-se **metadados**, os dados sobre o pacote. Instalado, o pacote importa-se como as outras bibliotecas: de qualquer programa do ambiente, em qualquer pasta.

O `pyproject.toml` escreve-se no formato TOML: secções entre parênteses retos, e uma linha `nome = valor` por dado. O do tema 07, sem a secção `[project.scripts]`, é este:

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

A secção `[build-system]` diz que ferramenta prepara o pacote para a instalação: o setuptools, a partir da versão 64. A `[project]` tem os metadados: o nome, a versão, uma descrição e a versão mínima do Python. A `[tool.setuptools]` diz que pasta é o pacote, para os testes não irem com ele. Sem ela, o `pip` encontra também a pasta `testes`, não sabe qual das duas é o pacote e pára com `Multiple top-level packages discovered`. Se o pacote usasse uma biblioteca de fora, ela entrava numa lista `dependencies`, na secção `[project]`, e o `pip` instalava-a com ele. O `pokedex` só usa a biblioteca do Python, e não a tem.

Com o ambiente ativo, na pasta do projeto, instala-se assim, com um ponto no fim, que quer dizer "esta pasta":

```bash
python -m pip install .
```

O `pip` descarrega o setuptools da internet, prepara o pacote e copia-o para dentro da pasta `.venv`. Perto do fim aparece `Successfully installed pokedex-0.7.0`, e depois dela pode vir o aviso da versão do `pip`. Na pasta do projeto podem ficar duas pastas novas, a `build` e a `pokedex.egg-info`, que se podem apagar. A partir daí, o `pokedex` importa-se de qualquer pasta, com o ambiente ativo. Na pasta de cima, este comando diz onde está o que se importou:

```bash
python -c "import pokedex; print(pokedex.__file__)"
```

```text
/Users/.../.venv/lib/python3.14/site-packages/pokedex/__init__.py
```

O `__file__` de um módulo é o caminho do ficheiro de onde veio. O que se importou foi a cópia, na pasta `site-packages`, a pasta do ambiente onde ficam as bibliotecas instaladas, e não o `pokedex` do projeto. Por isso, uma mudança no código só chega à cópia quando se instala outra vez. O comando `pytest` sozinho também passa a testar a cópia, e não o teu código: corre sempre os testes com `python -m pytest`, na pasta do projeto.

```mermaid
flowchart LR
    ficha["pyproject.toml"] --> pip["python -m pip install ."]
    codigo["pasta pokedex"] --> pip
    pip --> copia[".venv: a cópia do pokedex, em site-packages"]
    pip --> comando[".venv: o comando pokedex-menu, se houver pontos de entrada"]
```

O diagrama mostra o que o `pip` lê, à esquerda, e o que deixa no ambiente, à direita: a cópia do pacote e os comandos que a ficha pedir.

<details>
<summary>Para ires mais longe: instalar sem copiar, com o -e</summary>

O `python -m pip install -e .`, com o `-e` de "editable", editável, instala o pacote sem o copiar: o ambiente fica a apontar para a pasta `pokedex` do projeto. Uma mudança no código vê-se logo, sem instalar outra vez. É a forma habitual enquanto se escreve um pacote, e a cópia é a forma de quem só o usa.

</details>

### Um ponto de entrada é um comando

O menu corre com `python -m pokedex.menu`, e só a partir de uma pasta onde o Python encontre o pacote. Quem só quer jogar prefere escrever um comando curto, como escreve `pytest` ou `pip`.

Um **ponto de entrada**, em inglês entry point, é uma função do pacote que a instalação transforma num comando. O `pip` cria, dentro da pasta `.venv`, um pequeno programa com o nome do comando, que importa o módulo e chama a função.

Escreve-se numa secção `[project.scripts]` do `pyproject.toml`, com o nome do comando, o módulo e a função, separados por dois pontos. No `pyproject.toml` do tema 07, a secção fica entre a `[project]` e a `[tool.setuptools]`:

```toml
# Depois de instalar o pacote, o comando pokedex-menu corre a função main do
# pokedex/menu.py.
[project.scripts]
pokedex-menu = "pokedex.menu:main"
```

A função não recebe argumentos, e por isso é o `main` do menu, que faz tudo. Depois de mudar o `pyproject.toml`, instala-se outra vez, com `python -m pip install .`, e o `pip` troca a versão instalada pela nova. A partir daí, o comando `pokedex-menu` abre o menu, de qualquer pasta.

O comando fica dentro da pasta `.venv`, em `.venv/bin`, ou em `.venv\Scripts` no Windows, e por isso só existe com o ambiente ativo. Depois de um `deactivate`, o terminal responde que não conhece o comando. Como o menu guarda o `equipa.json` na pasta do terminal, cada pasta de onde se corre o `pokedex-menu` tem o seu ficheiro.

### Um pacote para levar

Para dar o jogo a um colega, copiar a pasta do projeto não serve bem. A pasta leva a `.venv`, com os caminhos do teu computador, e os testes, de que ele não precisa. O que se dá é um ficheiro com o pacote pronto a instalar.

**Distribuir** é preparar o pacote para outras pessoas o instalarem. A ferramenta `build`, uma dependência que se instala com o `pip`, faz dois ficheiros na pasta `dist`, a partir do `pyproject.toml`. Um deles é a **wheel**, o ficheiro `.whl`: o pacote já preparado, que o `pip` instala sem precisar de mais nada.

Com o ambiente ativo, na pasta do projeto, instala-se o `build` e corre-se, os dois com internet, porque o `build` também descarrega o setuptools:

```bash
python -m pip install build
python -m build
```

A última linha diz `Successfully built pokedex-0.7.0.tar.gz and pokedex-0.7.0-py3-none-any.whl`. O `.tar.gz` é o código, para quem quiser preparar o pacote no seu computador. A wheel tem no nome o pacote, a versão e para que Python serve. O `py3` é qualquer Python 3, o `none` diz que não tem código compilado, preso a uma versão do Python, e o `any` que serve em qualquer sistema. Num ambiente novo, noutra pasta ou noutro computador, a wheel instala-se com `python -m pip install pokedex-0.7.0-py3-none-any.whl`, e o comando `pokedex-menu` passa a existir lá.

<details>
<summary>Para ires mais longe: o PyPI</summary>

O `pip install pytest` vai buscar o pytest ao PyPI, o índice de pacotes do Python, em `pypi.org`. Qualquer pessoa pode publicar lá uma wheel, com uma conta e a ferramenta `twine`, e a partir daí o pacote instala-se pelo nome, em qualquer computador. O nome tem de ser único no índice, e o `pokedex` já existe lá, de outra pessoa. Para as aulas, a wheel fica no teu computador: distribuir não obriga a publicar.

</details>

### Código, configuração e dados

Num projeto destes, há coisas que mudam por razões diferentes. Um colega quer que o ficheiro se chame `minha-equipa.json`. Outro quer a versão 0.8 do pacote. E um jogador quer dar mais vida ao Charmander no ficheiro guardado. Se tudo estivesse misturado no mesmo sítio, cada mudança obrigava a mexer nas regras do jogo.

O código são as classes e as funções: as regras e o que o programa faz. A **configuração** são os valores que mudam a forma como o programa corre, sem mudar as regras. São o nome do ficheiro da equipa, o nível do registo e a versão do pacote. Os dados são o que o programa guarda e volta a ler, como a equipa do treinador, na sua representação externa.

A regra é guardar cada coisa no seu sítio. O código fica no pacote. A configuração fica num só sítio, à vista: numa constante no início de um módulo ou no `pyproject.toml`. Os dados ficam fora do pacote, escritos pelo programa, e verificam-se sempre que se leem. No projeto do tema 07, a separação fica assim:

| O que é | Onde está, no projeto do tema 07 |
| --- | --- |
| Código | Os módulos da pasta `pokedex` e os testes da pasta `testes` |
| Configuração | O `FICHEIRO_DA_EQUIPA = Path("equipa.json")`, no início do `menu.py`; o `basicConfig` do `__main__.py`; o `pyproject.toml` |
| Dados | O `equipa.json`, que o menu escreve e lê |

O `equipa.json` não entra no pacote nem vai para o Git como código: é o jogo de cada jogador. O nome do ficheiro muda numa linha, sem tocar nas regras. E a mudança feita à mão no `equipa.json` passa pela verificação do `carregar_treinador`, como qualquer dado que vem de fora.

## Exemplo guiado: o centro Pokémon nas duas interfaces

### O problema

> Depois de alguns combates, os Pokémon do treinador ficam com pouca vida, ou KO. Num centro Pokémon, a equipa inteira volta à vida máxima. O menu e a janela precisam de uma forma de curar a equipa.

### Onde fica a regra

A primeira pergunta é onde se escreve a cura. Na janela, um ciclo que pusesse `pokemon.vida = 150` em cada Pokémon funcionava. Mas o menu precisava do mesmo ciclo, e a regra "a cura põe a vida no máximo" ficava escrita duas vezes, com o 150 repetido. Curar é uma regra do jogo, e por isso fica no domínio: um método do `Pokemon` e outro do `Treinador`. As interfaces só os chamam.

### O método do Pokémon

O Pokémon sabe curar-se. O método usa a constante `VIDA_MAXIMA`, e passa pelo set da vida, como o `recuperar` das plantas:

```python
    def curar(self) -> None:
        """Põe a vida no máximo, 150, mesmo que o Pokémon esteja KO."""
        self.vida = VIDA_MAXIMA
```

A docstring diz o que não é óbvio: um Pokémon KO também se cura. É diferente do `recuperar`, que recusa um Pokémon KO. O método fica no `pokemon.py`, a seguir ao `verificar_vida`, e é herdado pelas três classes-filhas.

### O método do treinador

O treinador cura a equipa inteira, um Pokémon de cada vez. Percorre-se a si próprio, com o `for` que o `__iter__` do tema 06 permite:

```python
    def curar_equipa(self) -> None:
        """Põe a vida de todos os Pokémon da equipa no máximo, como um centro Pokémon."""
        for pokemon in self:
            pokemon.curar()
```

O método fica no `ginasio.py`, a seguir ao `pokemons_com_vida`. O treinador não sabe quanto é a vida máxima: pede a cada Pokémon que se cure, e cada um sabe o seu máximo.

### Os testes

Antes das interfaces, dois testes confirmam a regra, num ficheiro novo, o `testes/test_centro.py`. Os casos escolhem-se como no tema 05, para distinguirem o certo do errado. O primeiro usa um Pokémon KO: se o `curar` recusasse os KO, como faz o `recuperar`, este teste falhava. Uma equipa com dois Pokémon apanha um `curar_equipa` que só curasse o primeiro.

```python
"""test_centro.py: os testes do centro Pokémon, do exemplo guiado do guia."""

from pokedex import PokemonFogo, PokemonPlanta, Treinador


def test_curar_poe_a_vida_no_maximo_mesmo_ko():
    """Um Pokémon KO volta aos 150 de vida."""
    charmander = PokemonFogo("Charmander", 0, 40)

    charmander.curar()

    assert charmander.vida == 150


def test_curar_a_equipa_cura_todos():
    """O centro cura todos os Pokémon da equipa, e não só o primeiro."""
    ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 20, 40), PokemonPlanta("Bulbasaur", 0, 25, 20)])

    ash.curar_equipa()

    assert [pokemon.vida for pokemon in ash] == [150, 150]
```

Com o terminal na pasta do projeto, `python -m pytest` encontra o ficheiro novo na pasta `testes`, e a última linha diz `33 passed`: os 31 de antes e estes dois.

### As duas interfaces

No menu, a cura é a opção 4, com a chamada `treinador.curar_equipa()` e a mensagem, no ciclo que [O menu só pergunta e mostra](#o-menu-só-pergunta-e-mostra) mostra. Na janela, é o botão "Curar a equipa", que recebe o método `curar` sem parênteses, como em [Um botão recebe o método, sem parênteses](#um-botão-recebe-o-método-sem-parênteses). O método chama o mesmo `curar_equipa`, mostra a mensagem e volta a escrever a lista. Nenhuma das duas sabe o que é curar.

### O resultado

Para confirmar, joga-se nas duas interfaces. No menu, com o Ash, a opção 3 duas vezes deixa o Charmander KO e o Bulbasaur com 85 de vida. A opção 4 escreve "A equipa está curada.", e a opção 1 mostra os dois com a vida 150. Na janela, `python -m pokedex.janela` abre a janela do Ash, e dois cliques em "Desafiar a Misty" deixam a lista com "Charmander (Fogo), vida 0" e "Bulbasaur (Planta), vida 85". Um clique em "Curar a equipa" passa os dois a 150.

Se a opção 5 do menu vier a seguir, o `equipa.json` fica com a vida 150 nos dois. A persistência guarda o estado do treinador, seja qual for o método que o mudou. A janela não guarda: na próxima vez que abre, o Ash volta à vida do início. A regra nova mexeu em dois ficheiros do domínio, ganhou dois testes, e cada interface ganhou só a chamada e a mensagem.

## Erros frequentes

### `ImportError: attempted relative import with no known parent package`

Aparece quando se corre um módulo do pacote pelo nome do ficheiro, como `python pokedex/ginasio.py`. Quer dizer "import relativo sem um pacote conhecido": corrido assim, o ficheiro não sabe que é do pacote `pokedex`, e o ponto do `.erros` não aponta para lado nenhum. Corre o módulo pelo nome, com o `-m`, a partir da pasta do projeto: `python -m pokedex.menu`.

### O ambiente não está ativo

O início da linha do terminal não mostra `(.venv)`. Os sinais são quatro: o terminal não conhece o comando `python` (`command not found: python`), o `python -m pytest` diz `No module named pytest`, o `pokedex-menu` não é conhecido, ou o `pip` recusa instalar com `error: externally-managed-environment`. Num terminal novo, o ambiente tem de ser ativado outra vez, com o comando do teu sistema. Rever: [Um ambiente virtual isola as dependências](#um-ambiente-virtual-isola-as-dependências).

## Palavras novas deste guia

- Dependência: uma biblioteca que o projeto usa e que não vem com o Python, como o pytest.
- Ambiente virtual: uma pasta do projeto, em geral `.venv`, com um Python só para ele e as dependências desse projeto.
- Pacote: uma pasta de módulos com um `__init__.py`, que se importa por um nome; os módulos dela têm um nome composto, como `pokedex.pokemon`.
- Import relativo: um import de um módulo do mesmo pacote, com um ponto antes do nome, como `from .erros import EquipaCheia`.
- Serializar: passar um objeto para uma forma que se guarda ou se envia, como um texto em JSON.
- Representação externa: a forma de um objeto fora do programa, a partir da qual ele se pode refazer.
- `Path`: a classe do módulo `pathlib` que representa um caminho e sabe escrever, ler e confirmar o ficheiro.
- Caminho relativo: um caminho que conta a partir da pasta do terminal, como `Path("equipa.json")`.
- Desserializar: refazer um objeto a partir da sua representação externa, verificando os dados.
- `tmp_path`: a fixture do pytest que dá a cada teste uma pasta nova e vazia.
- Ida e volta: guardar um objeto, carregá-lo outra vez e confirmar que é o mesmo.
- Interface: a parte do programa que fala com o utilizador, como o menu e a janela, sem decidir as regras; também se diz camada de apresentação.
- Domínio: as classes que guardam as regras do jogo.
- Elemento: cada peça de uma janela do tkinter, como a raiz, uma lista, uma etiqueta ou um botão; em inglês, widget.
- Campo: o elemento `tk.Entry`, onde o utilizador escreve; o `get()` devolve o texto.
- `mainloop`: o método da raiz que fica à espera dos eventos da janela até ela se fechar.
- Evento: uma coisa que o utilizador faz na janela, como um clique.
- Metadados: os dados sobre o pacote, como o nome, a versão e a descrição.
- Ponto de entrada: uma função do pacote que a instalação transforma num comando.
- Distribuir: preparar o pacote para outras pessoas o instalarem.
- Wheel: o ficheiro `.whl` com o pacote preparado, pronto para o `pip` instalar.
- Configuração: os valores que mudam a forma como o programa corre, sem mudar as regras.

## O que vem a seguir

No [tema seguinte](08-api-com-fastapi.md), o pacote `pokedex` ganha uma terceira interface, uma API para a web, feita com a FastAPI, sobre as mesmas classes.

## Para saber mais

- [Virtual Environments and Packages](https://docs.python.org/3/tutorial/venv.html): os ambientes virtuais e o `pip`, no tutorial oficial do Python, em inglês.
- [Packages](https://docs.python.org/3/tutorial/modules.html#packages): os pacotes, o `__init__.py` e os imports relativos, no tutorial oficial, em inglês.
- [json](https://docs.python.org/3/library/json.html) e [pathlib](https://docs.python.org/3/library/pathlib.html): os dois módulos da parte 3, com todos os argumentos e métodos, em inglês.
- [tkinter](https://docs.python.org/3/library/tkinter.html): a biblioteca das janelas, com os elementos e o `mainloop`, em inglês.
- [Packaging Python Projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/): o `pyproject.toml`, o `build` e a publicação no PyPI, no guia oficial do empacotamento, em inglês.

![Rodapé](../../imagens/rodape.png)
