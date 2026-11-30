![Cabeçalho](../../imagens/cabecalho.png)

# Laboratório: Web e API Python com FastAPI

## O que vais construir

Vais pôr o ginásio Pokémon a responder pela web, com uma API em FastAPI no pacote `pokedex` do tema 07: ver a equipa, capturar, curar e combater. A API recusa os dados errados com 422 e as recusas do jogo com 409, e tem sete testes, que correm sem servidor. As classes do jogo não mudam. A pasta acaba assim, sem as pastas que o Python, o pytest e o ambiente virtual criam:

```text
ginasio-com-api/
├── pokedex/
│   ├── __init__.py
│   ├── __main__.py
│   ├── anunciadores.py
│   ├── api.py
│   ├── erros.py
│   ├── ginasio.py
│   ├── janela.py
│   ├── menu.py
│   ├── persistencia.py
│   └── pokemon.py
├── pyproject.toml
└── testes/
    ├── test_api.py
    ├── test_ginasio.py
    ├── test_persistencia.py
    └── test_pokemon.py
```

No fim, a página `/docs` da API mostra as cinco rotas:

```text
GET   /equipa         Ver Equipa
POST  /equipa         Capturar
POST  /equipa/curar   Curar
GET   /combates       Historico
POST  /combates       Desafiar
```

1. [Fase 1: A FastAPI liga um caminho a uma função](#fase-1-a-fastapi-liga-um-caminho-a-uma-função)
2. [Fase 2: Um modelo do Pydantic descreve o corpo](#fase-2-um-modelo-do-pydantic-descreve-o-corpo)
3. [Fase 3: Uma recusa do jogo passa a 409](#fase-3-uma-recusa-do-jogo-passa-a-409)
4. [Fase 4: O registo do combate volta com asdict](#fase-4-o-registo-do-combate-volta-com-asdict)
5. [Fase 5: O TestClient faz pedidos sem servidor](#fase-5-o-testclient-faz-pedidos-sem-servidor)
6. [Fase 6: Uma aplicação nova para cada teste](#fase-6-uma-aplicação-nova-para-cada-teste)
7. [Fase 7: A API é a terceira interface do pacote](#fase-7-a-api-é-a-terceira-interface-do-pacote)

## O que precisas

- O Python 3.9 ou mais recente: confirma com `python3 --version`, ou `py --version` no Windows.
- O VS Code, para os ficheiros e para o terminal, e um browser.
- Internet, para instalar as bibliotecas e para a página `/docs` aparecer.
- A versão 07 do ginásio, da [pasta 07 dos exemplos](../../exemplos/python-avancado/pokemon/07-pacotes-e-serializacao/), que copias na preparação.

## Preparar o projeto

1. Cria a pasta do projeto, `ginasio-com-api`, com uma cópia da pasta 07 dos exemplos, onde guardas os trabalhos da disciplina. A pasta fica fora da pasta do repositório dos alunos, porque os exemplos de lá têm testes com os mesmos nomes dos teus. Se tens o repositório no computador, copia a pasta `exemplos/python-avancado/pokemon/07-pacotes-e-serializacao` no Finder ou no Explorador de Ficheiros e muda o nome da cópia para `ginasio-com-api`. Se não o tens, cria as pastas da árvore abaixo. Depois, copia cada ficheiro da [pasta 07](../../exemplos/python-avancado/pokemon/07-pacotes-e-serializacao/): abre-o, copia tudo, cola num ficheiro com o mesmo nome, no sítio certo, e guarda. Usa os ficheiros dos exemplos, e não os teus do tema 07, porque são eles que dão as saídas deste laboratório.

   ```text
   ginasio-com-api/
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
   ├── pyproject.toml
   └── testes/
       ├── test_ginasio.py
       ├── test_persistencia.py
       └── test_pokemon.py
   ```

2. Abre a pasta no VS Code, com a opção `Open Folder...` do menu File, e abre um terminal no menu Terminal, com a opção New Terminal. Escreve `pwd`, ou `cd` na linha de comandos clássica do Windows. O que deves ver: o caminho da tua pasta, a acabar em `ginasio-com-api`.

3. Cria o ambiente virtual do projeto, que guarda as bibliotecas da API só para ele, como no tema 07. Rever: [Um ambiente virtual isola as dependências](07-pacotes-e-serializacao.md#um-ambiente-virtual-isola-as-dependências).

   ```bash
   python3 -m venv .venv
   ```

   No Windows, escreve `py -m venv .venv`. O que deves ver: nada no terminal, e uma pasta nova, `.venv`, no painel Explorer.

4. Ativa o ambiente. Em macOS e em Linux:

   ```bash
   source .venv/bin/activate
   ```

   No Windows, no PowerShell, o terminal que o VS Code abre, o comando é `.venv\Scripts\Activate.ps1`; na linha de comandos clássica, é `.venv\Scripts\activate.bat`. O que deves ver: o início da linha do terminal passa a ter `(.venv)`. A partir daqui, com o ambiente ativo, o comando é `python` em todos os sistemas, e é assim que o laboratório o escreve. Num terminal novo, o ambiente tem de ser ativado outra vez.

5. Instala as bibliotecas da API no ambiente. A FastAPI faz a API e traz o Pydantic, o uvicorn é o servidor, o httpx é o que o cliente de testes usa, e o pytest corre os testes. A Starlette é a biblioteca que a FastAPI usa por baixo. Fica abaixo da versão 1, porque a versão 1 escreve um aviso sobre o cliente de testes em todos os testes:

   ```bash
   python -m pip install fastapi uvicorn httpx pytest "starlette<1"
   ```

   O que deves ver: o `pip` descarrega as bibliotecas, e a última linha começa por `Successfully installed`, com os nomes e as versões. Pode aparecer a seguir um aviso de que há um `pip` mais recente, que começa por `WARNING: You are using pip version` ou por `[notice]`. Não é um erro, e não precisas de fazer nada. Se aparecer outra coisa, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

6. Confirma o ponto de partida, com os testes do tema 07:

   ```bash
   python -m pytest
   ```

   O que deves ver, da linha `collected` para baixo:

   ```text
   collected 31 items

   testes/test_ginasio.py ..........                                        [ 32%]
   testes/test_persistencia.py ......                                       [ 51%]
   testes/test_pokemon.py ...............                                   [100%]

   ============================== 31 passed in 0.04s ==============================
   ```

   Os 31 testes do pacote passam no ambiente novo. Se o teu Python for o 3.9, algumas saídas mudam, e o passo diz onde.

## Fase 1: A FastAPI liga um caminho a uma função

Crias o módulo da API, com uma só rota, e pões o servidor a correr. Cada rota é uma função com um decorador da aplicação, que diz o método e o caminho. Rever: [A FastAPI liga um caminho a uma função](08-api-com-fastapi.md#a-fastapi-liga-um-caminho-a-uma-função).

1. Cria o ficheiro `pokedex/api.py`, dentro da pasta `pokedex`, com esta primeira versão. A docstring do início já descreve a API inteira que constróis neste laboratório:

   ```python
   """API do ginásio com a FastAPI: a terceira interface do pacote pokedex.

   Como o menu e a janela, a API não tem regras do jogo: cada rota recebe um pedido
   HTTP, chama os métodos das classes do pacote e devolve a resposta em JSON. Uma
   recusa do jogo chega como exceção, e a rota transforma-a num código de estado
   HTTP, com a mensagem. O treinador e o ginásio vivem em memória: quando o
   servidor para, os combates perdem-se.

   Corre-se, a partir da pasta do projeto, com:

       python -m uvicorn pokedex.api:app --reload

   e a documentação das rotas abre-se no browser, em http://127.0.0.1:8000/docs.
   """

   from fastapi import FastAPI

   from .menu import criar_ash
   from .persistencia import pokemon_para_dicionario


   app = FastAPI(title="Pokédex do ginásio de Cerulean")
   treinador = criar_ash()


   @app.get("/equipa")
   def ver_equipa() -> list[dict]:
       """GET /equipa: devolve a equipa do treinador, um objeto por Pokémon."""
       return [pokemon_para_dicionario(pokemon) for pokemon in treinador]
   ```

2. Arranca o servidor, com o ambiente ativo, na pasta do projeto. O `pokedex.api:app` diz onde está a aplicação, e o `--reload` reinicia o servidor sempre que guardas um ficheiro. Rever: [O uvicorn põe a aplicação a escutar](08-api-com-fastapi.md#o-uvicorn-põe-a-aplicação-a-escutar).

   ```bash
   python -m uvicorn pokedex.api:app --reload
   ```

   O que deves ver:

   ```text
   INFO:     Will watch for changes in these directories: ['/Users/.../ginasio-com-api']
   INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
   INFO:     Started reloader process [35319] using StatReload
   INFO:     Started server process [35322]
   INFO:     Waiting for application startup.
   INFO:     Application startup complete.
   ```

   O servidor está a correr, e o terminal fica ocupado com ele. Os números entre parênteses retos mudam de vez para vez. Se aparecer outra coisa, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

3. No browser, abre `http://127.0.0.1:8000/equipa`. O que deves ver: o JSON da equipa, numa linha, que alguns browsers mostram arrumado.

   ```text
   [{"nome":"Charmander","tipo":"Fogo","vida":90,"ataque":40},{"nome":"Bulbasaur","tipo":"Planta","vida":110,"ataque":25,"regeneracao":20}]
   ```

   No terminal do servidor aparece a linha `INFO:     127.0.0.1:... - "GET /equipa HTTP/1.1" 200 OK`. O browser pediu `GET /equipa`, e o 200 diz que o `ver_equipa` respondeu bem. Pode aparecer também uma linha com `GET /favicon.ico` e `404 Not Found`: o browser pede o ícone do separador, e a API não o tem.

4. Antes de abrires `http://127.0.0.1:8000/`, sem caminho, prevê o que aparece. O que deves ver: `{"detail":"Not Found"}`, e no terminal um `404 Not Found`. A API não tem a rota `/`, e a FastAPI responde 404 a qualquer caminho que não conhece.

5. Abre `http://127.0.0.1:8000/docs`. Rever: [A página /docs mostra o contrato](08-api-com-fastapi.md#a-página-docs-mostra-o-contrato). O que deves ver: o título `Pokédex do ginásio de Cerulean` e uma linha azul, com `GET`, `/equipa` e `Ver Equipa`. Clica na linha, que se abre e mostra a docstring da função. Clica em `Try it out` e depois em `Execute`. Por baixo, em `Server response`, aparecem o `Code`, 200, e o `Response body`, com a equipa. A página é um cliente, como o browser, e fez o mesmo pedido.

6. Deixa o servidor a correr. As fases 2 a 4 usam-no, e o `--reload` reinicia-o sozinho quando guardas o `api.py`.

### Paragem 1

O servidor responde ao `GET /equipa` no browser e na página `/docs`, e responde 404 a um caminho que não existe.

Pensa antes de continuares: o menu escrevia `1. Charmander (Fogo), vida 90`, e a API devolve `{"nome":"Charmander","tipo":"Fogo","vida":90,"ataque":40}`. Porque é que a API não escreve a linha arrumada do menu? A resposta: o cliente da API é um programa, que precisa dos dados separados, campo a campo, para os usar à sua maneira. Uma aplicação de telemóvel pode mostrá-los numa lista com cores; uma linha de texto obrigava-a a desmontar a frase.

## Fase 2: Um modelo do Pydantic descreve o corpo

Acrescentas a captura, `POST /equipa`, que recebe o Pokémon no corpo do pedido. Um modelo do Pydantic descreve o corpo e recusa com 422 os dados que não cumprem as regras, antes de a rota correr. Rever: [Um modelo do Pydantic descreve o corpo](08-api-com-fastapi.md#um-modelo-do-pydantic-descreve-o-corpo).

1. No `pokedex/api.py`, substitui as linhas dos imports por estas. O `Literal` diz os valores aceites num campo, e o `BaseModel` e o `Field` são do Pydantic. Do `pokemon.py` vêm as classes de água, de fogo e de planta, e as constantes dos limites da vida e do ataque:

   ```python
   from typing import Literal

   from fastapi import FastAPI
   from pydantic import BaseModel, Field

   from .menu import criar_ash
   from .persistencia import pokemon_para_dicionario
   from .pokemon import ATAQUE_MAXIMO, ATAQUE_MINIMO, VIDA_MAXIMA, PokemonAgua, PokemonFogo, PokemonPlanta
   ```

2. A seguir aos imports, antes da linha `app = FastAPI(...)`, acrescenta o modelo do corpo, com duas linhas em branco antes e duas depois, como entre as funções do módulo. Rever: [Literal e Field: as regras de cada campo](08-api-com-fastapi.md#literal-e-field-as-regras-de-cada-campo).

   ```python
   class PokemonNovo(BaseModel):
       """O corpo de um pedido de captura, com a regra de cada campo.

       A FastAPI usa esta classe do Pydantic para verificar o JSON do pedido antes
       de chamar a rota: um campo em falta, um tipo errado ou um valor fora dos
       limites dá 422, e a rota nem chega a correr.
       """

       nome: str = Field(min_length=1, max_length=30)
       tipo: Literal["Fogo", "Água", "Planta"]
       # Os limites da vida e do ataque são as constantes do pokemon.py: se o jogo
       # mudar um limite, a API muda com ele.
       vida: int = Field(ge=1, le=VIDA_MAXIMA)
       ataque: int = Field(ge=ATAQUE_MINIMO, le=ATAQUE_MAXIMO)
       # Só as plantas usam a regeneração; nos outros tipos, fica o 0.
       regeneracao: int = Field(default=0, ge=0, le=50)
   ```

3. No fim do ficheiro, depois da função `ver_equipa`, acrescenta a rota da captura. O `status_code=201` muda o código das respostas que correm bem, porque a captura deixa um Pokémon novo na equipa. A rota escolhe a classe pelo tipo e pede ao treinador que capture:

   ```python
   @app.post("/equipa", status_code=201)
   def capturar(novo: PokemonNovo) -> dict:
       """POST /equipa: captura o Pokémon do corpo do pedido."""
       if novo.tipo == "Planta":
           pokemon = PokemonPlanta(novo.nome, novo.vida, novo.ataque, novo.regeneracao)
       elif novo.tipo == "Água":
           pokemon = PokemonAgua(novo.nome, novo.vida, novo.ataque)
       else:
           pokemon = PokemonFogo(novo.nome, novo.vida, novo.ataque)
       treinador.capturar(pokemon)
       return pokemon_para_dicionario(pokemon)
   ```

   Guarda. O que deves ver no terminal do servidor: `WARNING:  StatReload detected changes in 'pokedex/api.py'. Reloading...`, e as linhas de arranque outra vez. O `--reload` viu a mudança e arrancou a aplicação nova.

4. Recarrega a página `/docs` no browser. O que deves ver: uma linha verde nova, com `POST`, `/equipa` e `Capturar`. Abre-a, clica em `Try it out`, e substitui o texto da caixa `Request body` por este corpo:

   ```json
   {"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45}
   ```

   Clica em `Execute`. O que deves ver: o `Code` 201 e, no `Response body`, o Squirtle. Na linha do `GET /equipa`, um novo `Execute` mostra a equipa com três Pokémon.

5. Na captura, troca o tipo do corpo para `"Elétrico"` e clica em `Execute`. O que deves ver: o `Code` 422, com `Error: Unprocessable Content` ao lado, e este `Response body`:

   ```json
   {
     "detail": [
       {
         "type": "literal_error",
         "loc": [
           "body",
           "tipo"
         ],
         "msg": "Input should be 'Fogo', 'Água' or 'Planta'",
         "input": "Elétrico",
         "ctx": {
           "expected": "'Fogo', 'Água' or 'Planta'"
         }
       }
     ]
   }
   ```

   O `loc` diz onde está o problema, no campo `tipo` do corpo, e o `msg` diz que o valor devia ser um dos três tipos. Com o Python 3.9, as palavras ao lado do 422 são `Unprocessable Entity`. A rota nem correu: o `GET /equipa` continua a mostrar três Pokémon.

6. Volta a pôr o tipo `"Água"` e troca a vida para `151`. O que deves ver: o `Code` 422 e, no `msg`, `Input should be less than or equal to 150`. O `Field(ge=1, le=150)` da vida recusou-a.

7. Tira, de propósito, o `Literal` do modelo: troca a linha `tipo: Literal["Fogo", "Água", "Planta"]` por `tipo: str` e guarda. Envia outra vez o corpo do Squirtle do passo 4, com o tipo trocado para `"Elétrico"`. Antes de clicares em `Execute`, prevê o código e o tipo que voltam. O que deves ver: o `Code` 201 e, no corpo, `"tipo": "Fogo"`. Sem o `Literal`, o `"Elétrico"` é um texto como outro qualquer, o `if` da rota não o reconhece, e o `else` captura-o como Pokémon de fogo. Repõe a linha com o `Literal` e guarda.

### Paragem 2

A captura aceita um Pokémon certo com 201 e recusa com 422 um tipo que não existe e uma vida acima de 150. Cada vez que guardas o ficheiro, o servidor reinicia, e a equipa volta a ter só dois Pokémon.

O modelo fica antes da aplicação, porque a rota o usa como anotação. A aplicação e o treinador são criados uma vez, quando o módulo é importado, e as duas rotas usam o mesmo treinador.

Pensa antes de continuares: o set da vida do `Pokemon` corrige uma vida de 151 para 150, sem erro. Porque é que a API a recusa, em vez de deixar a classe corrigi-la? A resposta: o cliente pediu um Pokémon com 151 de vida. Se a API o capturasse com 150, o cliente recebia outro Pokémon, sem saber porquê. Com o 422, fica a saber que os dados estavam errados e o que tem de mudar.

## Fase 3: Uma recusa do jogo passa a 409

Vês o que acontece quando o jogo recusa um pedido bem escrito, e transformas a recusa numa resposta 409, com a mensagem do treinador. A rota apanha a exceção do domínio e lança uma `HTTPException`. Rever: [Uma recusa do jogo passa a 409](08-api-com-fastapi.md#uma-recusa-do-jogo-passa-a-409).

1. Na página `/docs`, na captura, põe na caixa `Request body` o corpo do Squirtle do passo 4 da fase 2, e clica em `Execute` cinco vezes seguidas. Rever: [Uma exceção que ninguém apanha dá 500](08-api-com-fastapi.md#uma-exceção-que-ninguém-apanha-dá-500). O que deves ver: quatro respostas 201 e, à quinta, o `Code` 500, com o corpo `Internal Server Error`. A equipa tinha dois Pokémon, e o quinto Squirtle seria o sétimo. No terminal do servidor aparecem o pedido com o 500, a linha `ERROR:    Exception in ASGI application` e um traceback comprido. ASGI é o nome da forma como o uvicorn e a aplicação falam um com o outro. O traceback acaba assim:

   ```text
   pokedex.erros.EquipaCheia: Ash já tem 6 Pokémon e não pode capturar Squirtle.
   ```

   O treinador recusou a captura com a `EquipaCheia`, como no tema 04, mas a rota não a apanhou. O cliente só recebe o 500 e não fica a saber que a equipa está cheia.

2. No `pokedex/api.py`, troca a linha do import da FastAPI por esta, que traz também a `HTTPException`:

   ```python
   from fastapi import FastAPI, HTTPException
   ```

   Antes da linha `from .menu import criar_ash`, acrescenta a linha que traz a exceção do treinador:

   ```python
   from .erros import EquipaCheia
   ```

3. Substitui a função `capturar` inteira por esta versão. A docstring passa a dizer o 409, e a chamada ao `capturar` do treinador fica dentro de um `try`:

   ```python
   @app.post("/equipa", status_code=201)
   def capturar(novo: PokemonNovo) -> dict:
       """POST /equipa: captura o Pokémon do corpo do pedido, ou responde 409 com a equipa cheia."""
       if novo.tipo == "Planta":
           pokemon = PokemonPlanta(novo.nome, novo.vida, novo.ataque, novo.regeneracao)
       elif novo.tipo == "Água":
           pokemon = PokemonAgua(novo.nome, novo.vida, novo.ataque)
       else:
           pokemon = PokemonFogo(novo.nome, novo.vida, novo.ataque)
       try:
           treinador.capturar(pokemon)
       except EquipaCheia as erro:
           # O pedido está bem escrito, mas choca com o estado da equipa: 409.
           raise HTTPException(status_code=409, detail=str(erro))
       return pokemon_para_dicionario(pokemon)
   ```

   Guarda. O servidor reinicia, e a equipa volta a ter dois Pokémon.

4. Envia outra vez o Squirtle cinco vezes. Antes do quinto `Execute`, prevê o código e o corpo. O que deves ver: quatro 201 e, à quinta, o `Code` 409, com `Error: Conflict`, e este corpo:

   ```json
   {
     "detail": "Ash já tem 6 Pokémon e não pode capturar Squirtle."
   }
   ```

   A mensagem é a da `EquipaCheia`, que o `str(erro)` passou para o `detail`. No terminal do servidor, o pedido aparece com `409 Conflict`, sem traceback: a recusa é uma resposta normal, e não uma falha.

### Paragem 3

A sétima captura responde 409, com a mensagem do treinador, e o servidor não escreve nenhum traceback. No `api.py`, só mudaram a linha da FastAPI, a linha nova do `.erros` e a função `capturar`.

Pensa antes de continuares: o corpo do Squirtle é o mesmo nos cinco pedidos. Porque é que o quinto recebe 409, e não 422 como a vida de 151? A resposta: os dados do Squirtle cumprem o modelo, e o mesmo pedido foi aceite quatro vezes. O quinto choca com o estado da equipa, que já tem seis. Uma vida de 151 nunca seria aceite, em estado nenhum.

## Fase 4: O registo do combate volta com asdict

Acrescentas as três rotas que faltam: curar, combater e o histórico. O combate devolve o registo, um objeto `Combate`, passado a dicionário com o `asdict`. Rever: [O registo do combate volta com asdict](08-api-com-fastapi.md#o-registo-do-combate-volta-com-asdict).

1. No `pokedex/api.py`, substitui os imports por estes. Entram o `asdict`, a segunda exceção do ginásio e o `criar_ginasio` do menu, que cria o ginásio de Cerulean com a Misty:

   ```python
   from dataclasses import asdict
   from typing import Literal

   from fastapi import FastAPI, HTTPException
   from pydantic import BaseModel, Field

   from .erros import EquipaCheia, SemPokemonComVida
   from .menu import criar_ash, criar_ginasio
   from .persistencia import pokemon_para_dicionario
   from .pokemon import ATAQUE_MAXIMO, ATAQUE_MINIMO, VIDA_MAXIMA, PokemonAgua, PokemonFogo, PokemonPlanta
   ```

2. Logo a seguir à linha `treinador = criar_ash()`, acrescenta a linha que cria o ginásio:

   ```python
   ginasio = criar_ginasio()
   ```

3. Depois da função `capturar`, acrescenta a rota da cura. Responde 200, o código por omissão, porque não deixa nada novo. Uma função de rota continua a ser uma função, e por isso o `curar` pode chamar o `ver_equipa` para devolver a equipa curada:

   ```python
   @app.post("/equipa/curar")
   def curar() -> list[dict]:
       """POST /equipa/curar: cura a equipa e devolve-a."""
       treinador.curar_equipa()
       return ver_equipa()
   ```

4. No fim do ficheiro, acrescenta as rotas do combate e do histórico. O combate responde 201, porque deixa um registo novo no histórico, ou 409, quando o ginásio o recusa:

   ```python
   @app.post("/combates", status_code=201)
   def desafiar() -> dict:
       """POST /combates: o treinador desafia o ginásio; devolve o registo do combate, ou 409."""
       try:
           ginasio.combater(treinador)
       except SemPokemonComVida as erro:
           raise HTTPException(status_code=409, detail=str(erro))
       # O asdict passa a dataclass Combate a dicionário, que a FastAPI escreve em JSON.
       return asdict(ginasio.combates[-1])


   @app.get("/combates")
   def historico() -> list[dict]:
       """GET /combates: devolve o histórico dos combates do ginásio."""
       return [asdict(combate) for combate in ginasio.combates]
   ```

   Guarda, e recarrega a página `/docs`. O que deves ver: cinco linhas, com as três rotas novas.

5. Abre o `POST /combates`, clica em `Try it out` e em `Execute` três vezes, a olhar para o terminal do servidor. O que deves ver: em cada combate, os ataques no terminal e um `Code` 201 na página. Os corpos são estes, pela ordem:

   ```text
   {"desafiante":"Ash","pokemon_desafiante":"Charmander","vencedor":"Misty"}
   {"desafiante":"Ash","pokemon_desafiante":"Bulbasaur","vencedor":"Ash"}
   {"desafiante":"Ash","pokemon_desafiante":"Bulbasaur","vencedor":"Ash"}
   ```

   Os ataques são os `print` do jogo, e por isso aparecem no terminal onde o servidor corre, e não na resposta. No primeiro combate, o Charmander fica KO; nos outros dois, o Bulbasaur derrota o Staryu e a Starmie.

6. Antes do quarto `Execute`, prevê o código. O que deves ver: o `Code` 409 e o corpo com `"detail": "Não há combate em Cerulean: um dos treinadores não tem Pokémon com vida."`. A Misty já não tem Pokémon com vida. No terminal aparece a linha `Combate recusado em Cerulean: Ash contra Misty, sem Pokémon com vida.`, que o ginásio escreve no registo com o `logger.warning`.

7. No `GET /combates`, um `Execute` mostra a lista com os três registos dos combates que houve, pela ordem. No `POST /equipa/curar`, um `Execute` responde 200, com a equipa do Ash com 150 de vida em cada Pokémon. Um novo `POST /combates` continua a responder 409: a cura é a da equipa do Ash, e a Misty continua sem Pokémon com vida.

8. Tira, de propósito, o `asdict` do combate: troca a linha `return asdict(ginasio.combates[-1])` por `return ginasio.combates[-1]`, e guarda. Faz um `POST /combates`. O que deves ver: o `Code` 500 e, no terminal, um traceback com a linha `fastapi.exceptions.ResponseValidationError: 1 validation error:` e, por baixo, `'msg': 'Input should be a valid dictionary'`. As duas últimas linhas apontam a rota: `File ".../pokedex/api.py", line 81, in desafiar` e `POST /combates`. A anotação `-> dict` diz à FastAPI o que a rota devolve, e ela confirmou-o antes de responder. Repõe o `asdict` e guarda.

9. Para o servidor com Ctrl+C, no terminal dele. O que deves ver: as linhas `Shutting down` e `Stopping reloader process`, e o terminal volta à linha de comandos, com o `(.venv)` no início. Os testes das fases seguintes não precisam do servidor.

### Paragem 4

A API cumpre o contrato do guia, com as cinco rotas. O `pokedex/api.py` inteiro, no fim desta fase:

```python
"""API do ginásio com a FastAPI: a terceira interface do pacote pokedex.

Como o menu e a janela, a API não tem regras do jogo: cada rota recebe um pedido
HTTP, chama os métodos das classes do pacote e devolve a resposta em JSON. Uma
recusa do jogo chega como exceção, e a rota transforma-a num código de estado
HTTP, com a mensagem. O treinador e o ginásio vivem em memória: quando o
servidor para, os combates perdem-se.

Corre-se, a partir da pasta do projeto, com:

    python -m uvicorn pokedex.api:app --reload

e a documentação das rotas abre-se no browser, em http://127.0.0.1:8000/docs.
"""

from dataclasses import asdict
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .erros import EquipaCheia, SemPokemonComVida
from .menu import criar_ash, criar_ginasio
from .persistencia import pokemon_para_dicionario
from .pokemon import ATAQUE_MAXIMO, ATAQUE_MINIMO, VIDA_MAXIMA, PokemonAgua, PokemonFogo, PokemonPlanta


class PokemonNovo(BaseModel):
    """O corpo de um pedido de captura, com a regra de cada campo.

    A FastAPI usa esta classe do Pydantic para verificar o JSON do pedido antes
    de chamar a rota: um campo em falta, um tipo errado ou um valor fora dos
    limites dá 422, e a rota nem chega a correr.
    """

    nome: str = Field(min_length=1, max_length=30)
    tipo: Literal["Fogo", "Água", "Planta"]
    # Os limites da vida e do ataque são as constantes do pokemon.py: se o jogo
    # mudar um limite, a API muda com ele.
    vida: int = Field(ge=1, le=VIDA_MAXIMA)
    ataque: int = Field(ge=ATAQUE_MINIMO, le=ATAQUE_MAXIMO)
    # Só as plantas usam a regeneração; nos outros tipos, fica o 0.
    regeneracao: int = Field(default=0, ge=0, le=50)


app = FastAPI(title="Pokédex do ginásio de Cerulean")
treinador = criar_ash()
ginasio = criar_ginasio()


@app.get("/equipa")
def ver_equipa() -> list[dict]:
    """GET /equipa: devolve a equipa do treinador, um objeto por Pokémon."""
    return [pokemon_para_dicionario(pokemon) for pokemon in treinador]


@app.post("/equipa", status_code=201)
def capturar(novo: PokemonNovo) -> dict:
    """POST /equipa: captura o Pokémon do corpo do pedido, ou responde 409 com a equipa cheia."""
    if novo.tipo == "Planta":
        pokemon = PokemonPlanta(novo.nome, novo.vida, novo.ataque, novo.regeneracao)
    elif novo.tipo == "Água":
        pokemon = PokemonAgua(novo.nome, novo.vida, novo.ataque)
    else:
        pokemon = PokemonFogo(novo.nome, novo.vida, novo.ataque)
    try:
        treinador.capturar(pokemon)
    except EquipaCheia as erro:
        # O pedido está bem escrito, mas choca com o estado da equipa: 409.
        raise HTTPException(status_code=409, detail=str(erro))
    return pokemon_para_dicionario(pokemon)


@app.post("/equipa/curar")
def curar() -> list[dict]:
    """POST /equipa/curar: cura a equipa e devolve-a."""
    treinador.curar_equipa()
    return ver_equipa()


@app.post("/combates", status_code=201)
def desafiar() -> dict:
    """POST /combates: o treinador desafia o ginásio; devolve o registo do combate, ou 409."""
    try:
        ginasio.combater(treinador)
    except SemPokemonComVida as erro:
        raise HTTPException(status_code=409, detail=str(erro))
    # O asdict passa a dataclass Combate a dicionário, que a FastAPI escreve em JSON.
    return asdict(ginasio.combates[-1])


@app.get("/combates")
def historico() -> list[dict]:
    """GET /combates: devolve o histórico dos combates do ginásio."""
    return [asdict(combate) for combate in ginasio.combates]
```

O modelo vem primeiro, depois o treinador e o ginásio, criados uma vez, e por fim as cinco rotas, cada uma com a sua função. Todas as rotas usam o mesmo treinador e o mesmo ginásio, e nenhuma tem uma regra do jogo: chamam os métodos das classes e traduzem as recusas.

Pensa antes de continuares: se parares o servidor e o arrancares outra vez, o histórico dos combates volta a estar vazio. Porquê? A resposta: o treinador e o ginásio são objetos em memória, criados quando o módulo é importado. Quando o processo do servidor acaba, os objetos acabam com ele, e um processo novo cria-os outra vez, de raiz.

## Fase 5: O TestClient faz pedidos sem servidor

Escreves os primeiros testes da API, que fazem os pedidos à aplicação em memória, sem servidor. O `TestClient` tem um método por método do HTTP, e a resposta traz o código e o corpo. Rever: [O TestClient faz pedidos sem servidor](08-api-com-fastapi.md#o-testclient-faz-pedidos-sem-servidor).

1. Cria o ficheiro `testes/test_api.py`, dentro da pasta `testes`, com esta primeira versão. O cliente é criado uma vez, no início do ficheiro, com a aplicação do `api.py`:

   ```python
   """Testes da API do ginásio, o código das aulas de Python avançado.

   O TestClient da FastAPI faz os pedidos HTTP à aplicação em memória, sem
   servidor nem rede, e devolve a resposta, com o código de estado e o JSON.
   """

   from fastapi.testclient import TestClient

   from pokedex.api import app

   cliente = TestClient(app)


   def test_a_equipa_comeca_com_dois_pokemon():
       """GET /equipa responde 200 com o Charmander e o Bulbasaur."""
       resposta = cliente.get("/equipa")

       assert resposta.status_code == 200
       assert [pokemon["nome"] for pokemon in resposta.json()] == ["Charmander", "Bulbasaur"]
   ```

2. Corre só este ficheiro de testes:

   ```bash
   python -m pytest testes/test_api.py
   ```

   O que deves ver, conforme as versões que o `pip` instalou:

   ```text
   collected 1 item

   testes/test_api.py .                                                     [100%]

   =============================== warnings summary ===============================
   .venv/lib/python3.14/site-packages/starlette/testclient.py:45
     /Users/.../ginasio-com-api/.venv/lib/python3.14/site-packages/starlette/testclient.py:45: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
       _PortalFactoryType = Callable[[], AbstractContextManager[anyio.abc.BlockingPortal]]

   -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
   ========================= 1 passed, 1 warning in 0.40s =========================
   ```

   O teste passou. O aviso não vem do teu código: é a Starlette a avisar de uma mudança noutra biblioteca, a anyio, e aparece em todos os testes que usam o `TestClient`. Com o Python 3.9, as versões são outras, e o aviso não aparece: o resultado é só `1 passed`.

3. Para o aviso não esconder o resultado dos testes, o pytest pode ignorá-lo. No fim do `pyproject.toml`, depois da linha `packages = ["pokedex"]`, deixa uma linha em branco e acrescenta esta secção:

   ```toml
   [tool.pytest.ini_options]
   # O cliente de testes da Starlette avisa de uma mudança da biblioteca anyio, que
   # não vem deste código. O aviso fica escondido, para o resultado dos testes se ler.
   filterwarnings = ["ignore:The anyio.abc.BlockingPortal alias is deprecated:DeprecationWarning"]
   ```

   Corre outra vez `python -m pytest testes/test_api.py`. O que deves ver: `1 passed`, sem o `warnings summary`. A secção `[tool.pytest.ini_options]` é a configuração do pytest no `pyproject.toml`, e o `filterwarnings` manda ignorar os avisos que começam por aquele texto.

4. No fim do `testes/test_api.py`, acrescenta o teste da captura, que confirma o código, o corpo e o efeito na equipa:

   ```python
   def test_capturar_um_pokemon_responde_201_e_junta_o_a_equipa():
       """POST /equipa com um Pokémon certo responde 201, e ele passa a estar na equipa."""
       resposta = cliente.post("/equipa", json={"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45})

       assert resposta.status_code == 201
       assert resposta.json() == {"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45}
       assert len(cliente.get("/equipa").json()) == 3
   ```

   Corre `python -m pytest testes/test_api.py`. O que deves ver: `2 passed`.

5. Tira, de propósito, o `status_code=201` da rota da captura, no `api.py`: a linha fica `@app.post("/equipa")`. Guarda e corre os testes da API. O que deves ver: `1 failed, 1 passed`, e, na secção `FAILURES`, estas linhas:

   ```text
   >       assert resposta.status_code == 201
   E       assert 200 == 201
   ```

   Sem o `status_code`, a FastAPI responde 200, o código por omissão, e o teste deu por isso. O teste guarda o contrato: uma mudança no código de estado, que nenhum `print` mostrava, parte um teste. Repõe o `status_code=201` e guarda.

6. Corre todos os testes do projeto, com `python -m pytest`. O que deves ver: `33 passed`, com o `testes/test_api.py` na primeira linha, com dois pontos.

### Paragem 5

Os dois testes da API passam, sem servidor, e sem o aviso da anyio. O `pyproject.toml` tem a secção do pytest no fim.

Pensa antes de continuares: o servidor do uvicorn está parado desde a fase 4. Como é que os testes chegaram à API? A resposta: o `TestClient` importa a aplicação, o objeto `app` do `api.py`, e entrega-lhe os pedidos diretamente, em memória, como o uvicorn faria. Não há rede nem porta, e por isso os testes não precisam do servidor.

## Fase 6: Uma aplicação nova para cada teste

Acrescentas um teste que falha por causa do anterior, e resolves o problema com uma função que cria uma aplicação nova, chamada por uma fixture para cada teste. As rotas passam a ser funções de dentro dessa função. Rever: [Uma aplicação nova para cada teste](08-api-com-fastapi.md#uma-aplicação-nova-para-cada-teste).

1. No fim do `testes/test_api.py`, acrescenta o teste do tipo que não existe, que confirma o 422 e que a equipa fica com os seus dois Pokémon:

   ```python
   def test_um_tipo_que_nao_existe_responde_422():
       """O Pydantic recusa um tipo fora da lista, e a equipa fica como estava."""
       resposta = cliente.post("/equipa", json={"nome": "Pikachu", "tipo": "Elétrico", "vida": 80, "ataque": 30})

       assert resposta.status_code == 422
       assert len(cliente.get("/equipa").json()) == 2
   ```

   Antes de correres os testes da API, prevê se os três passam. O que deves ver: `1 failed, 2 passed`, e, na secção `FAILURES`, estas linhas, entre outras:

   ```text
   >       assert len(cliente.get("/equipa").json()) == 2
   E       AssertionError: assert 3 == 2
   ```

   O 422 veio, mas a equipa tem três Pokémon. O terceiro é o Squirtle do teste da captura, que correu antes, com o mesmo cliente e a mesma aplicação.

2. Corre só o teste novo, com o nome do ficheiro, dois pontos duas vezes e o nome do teste:

   ```bash
   python -m pytest testes/test_api.py::test_um_tipo_que_nao_existe_responde_422
   ```

   O que deves ver: `1 passed`. Sozinho, o teste encontra a equipa como o `api.py` a cria. É o problema do tema 05: os testes partilham o mesmo treinador, criado uma só vez, quando o `api.py` é importado.

3. No `pokedex/api.py`, mesmo antes da linha `app = FastAPI(...)`, acrescenta o início da função que vai criar a aplicação, com a sua docstring:

   ```python
   def criar_aplicacao() -> FastAPI:
       """Cria a aplicação, com um treinador e um ginásio novos, guardados em memória.

       Cada chamada cria uma aplicação nova, com o seu próprio treinador: os
       testes usam-na para cada um começar do mesmo estado.
       """
   ```

4. Seleciona todas as linhas desde `app = FastAPI(...)` até ao fim do ficheiro e carrega na tecla Tab. O VS Code acrescenta quatro espaços a cada linha, e tudo passa a estar dentro do `criar_aplicacao`: a aplicação, o treinador, o ginásio e as cinco rotas. Dentro de uma função, basta uma linha em branco entre as partes, como entre os métodos de uma classe. Apaga uma das duas linhas em branco que estão antes de cada rota.

5. No fim do ficheiro, acrescenta o fim da função e a aplicação do uvicorn. A última linha da função é `return app`, com quatro espaços, dentro dela. Por baixo, deixa duas linhas em branco e acrescenta estas duas, encostadas à esquerda, fora da função:

   ```python
   # A aplicação que o uvicorn arranca: python -m uvicorn pokedex.api:app
   app = criar_aplicacao()
   ```

   A função cria uma aplicação nova de cada vez que é chamada, com o seu treinador e o seu ginásio. A última linha chama-a uma vez, para o uvicorn continuar a encontrar o `app` no `pokedex.api:app`. O ficheiro completo está na paragem desta fase, para conferires o recuo de cada linha.

6. Corre os testes da API. O que deves ver: outra vez `1 failed, 2 passed`, com o mesmo `assert 3 == 2`. O ficheiro de testes ainda importa o `app` e cria um só cliente, no início: a aplicação continua a ser só uma para os três testes.

7. No `testes/test_api.py`, substitui tudo o que vem antes do primeiro teste, a docstring, os imports e a linha do `cliente`, por este início. A docstring passa a falar da fixture, e entra o `import pytest`. O import do `api.py` passa a ser o do `criar_aplicacao`, e a fixture dá a cada teste um cliente com uma aplicação nova:

   ```python
   """Testes da API do ginásio, o código das aulas de Python avançado.

   O TestClient da FastAPI faz os pedidos HTTP à aplicação em memória, sem
   servidor nem rede, e devolve a resposta, com o código de estado e o JSON. A
   fixture cria uma aplicação nova para cada teste, e por isso nenhum teste vê as
   capturas ou os combates de outro.
   """

   import pytest
   from fastapi.testclient import TestClient

   from pokedex.api import criar_aplicacao


   @pytest.fixture
   def cliente():
       """Devolve um cliente de testes ligado a uma aplicação nova."""
       return TestClient(criar_aplicacao())
   ```

   Depois, acrescenta o parâmetro `cliente` aos três testes, para cada um receber o cliente da fixture. A primeira linha do primeiro teste fica `def test_a_equipa_comeca_com_dois_pokemon(cliente):`, e as dos outros dois mudam da mesma forma.

   Corre os testes da API. O que deves ver: `3 passed`. Cada teste recebe um cliente com a sua aplicação, e o Squirtle do teste da captura fica só na aplicação desse teste.

8. No fim do `testes/test_api.py`, acrescenta os outros quatro testes: a vida acima do máximo, a sétima captura e os dois combates:

   ```python
   def test_uma_vida_acima_do_maximo_responde_422(cliente):
       """A vida 151 passa o limite do campo, e o pedido é recusado com 422."""
       resposta = cliente.post("/equipa", json={"nome": "Onix", "tipo": "Fogo", "vida": 151, "ataque": 30})

       assert resposta.status_code == 422


   def test_a_setima_captura_responde_409(cliente):
       """Com seis Pokémon na equipa, a captura seguinte responde 409, com a mensagem do treinador."""
       for numero in range(4):
           cliente.post("/equipa", json={"nome": f"Vulpix {numero + 1}", "tipo": "Fogo", "vida": 60, "ataque": 20})

       resposta = cliente.post("/equipa", json={"nome": "Ponyta", "tipo": "Fogo", "vida": 60, "ataque": 20})

       assert resposta.status_code == 409
       assert "não pode capturar Ponyta" in resposta.json()["detail"]


   def test_um_combate_responde_201_e_fica_no_historico(cliente):
       """POST /combates faz o combate, e GET /combates mostra-o no histórico."""
       resposta = cliente.post("/combates")

       assert resposta.status_code == 201
       assert resposta.json() == {"desafiante": "Ash", "pokemon_desafiante": "Charmander", "vencedor": "Misty"}
       assert cliente.get("/combates").json() == [resposta.json()]


   def test_sem_pokemon_com_vida_o_combate_responde_409(cliente):
       """Depois de a Misty ficar sem Pokémon com vida, o combate seguinte responde 409."""
       codigos = [cliente.post("/combates").status_code for _ in range(4)]

       assert codigos == [201, 201, 201, 409]
   ```

   O teste da sétima captura enche a equipa pela própria API, porque não chega ao treinador, que está dentro da aplicação. O dos quatro combates guarda os códigos numa lista, com uma list comprehension. Corre os testes da API. O que deves ver: `7 passed`.

### Paragem 6

Os sete testes da API passam, juntos ou sozinhos, por qualquer ordem. O `pokedex/api.py` já é o da versão final, e fica assim:

```python
"""API do ginásio com a FastAPI: a terceira interface do pacote pokedex.

Como o menu e a janela, a API não tem regras do jogo: cada rota recebe um pedido
HTTP, chama os métodos das classes do pacote e devolve a resposta em JSON. Uma
recusa do jogo chega como exceção, e a rota transforma-a num código de estado
HTTP, com a mensagem. O treinador e o ginásio vivem em memória: quando o
servidor para, os combates perdem-se.

Corre-se, a partir da pasta do projeto, com:

    python -m uvicorn pokedex.api:app --reload

e a documentação das rotas abre-se no browser, em http://127.0.0.1:8000/docs.
"""

from dataclasses import asdict
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .erros import EquipaCheia, SemPokemonComVida
from .menu import criar_ash, criar_ginasio
from .persistencia import pokemon_para_dicionario
from .pokemon import ATAQUE_MAXIMO, ATAQUE_MINIMO, VIDA_MAXIMA, PokemonAgua, PokemonFogo, PokemonPlanta


class PokemonNovo(BaseModel):
    """O corpo de um pedido de captura, com a regra de cada campo.

    A FastAPI usa esta classe do Pydantic para verificar o JSON do pedido antes
    de chamar a rota: um campo em falta, um tipo errado ou um valor fora dos
    limites dá 422, e a rota nem chega a correr.
    """

    nome: str = Field(min_length=1, max_length=30)
    tipo: Literal["Fogo", "Água", "Planta"]
    # Os limites da vida e do ataque são as constantes do pokemon.py: se o jogo
    # mudar um limite, a API muda com ele.
    vida: int = Field(ge=1, le=VIDA_MAXIMA)
    ataque: int = Field(ge=ATAQUE_MINIMO, le=ATAQUE_MAXIMO)
    # Só as plantas usam a regeneração; nos outros tipos, fica o 0.
    regeneracao: int = Field(default=0, ge=0, le=50)


def criar_aplicacao() -> FastAPI:
    """Cria a aplicação, com um treinador e um ginásio novos, guardados em memória.

    Cada chamada cria uma aplicação nova, com o seu próprio treinador: os
    testes usam-na para cada um começar do mesmo estado.
    """
    app = FastAPI(title="Pokédex do ginásio de Cerulean")
    treinador = criar_ash()
    ginasio = criar_ginasio()

    @app.get("/equipa")
    def ver_equipa() -> list[dict]:
        """GET /equipa: devolve a equipa do treinador, um objeto por Pokémon."""
        return [pokemon_para_dicionario(pokemon) for pokemon in treinador]

    @app.post("/equipa", status_code=201)
    def capturar(novo: PokemonNovo) -> dict:
        """POST /equipa: captura o Pokémon do corpo do pedido, ou responde 409 com a equipa cheia."""
        if novo.tipo == "Planta":
            pokemon = PokemonPlanta(novo.nome, novo.vida, novo.ataque, novo.regeneracao)
        elif novo.tipo == "Água":
            pokemon = PokemonAgua(novo.nome, novo.vida, novo.ataque)
        else:
            pokemon = PokemonFogo(novo.nome, novo.vida, novo.ataque)
        try:
            treinador.capturar(pokemon)
        except EquipaCheia as erro:
            # O pedido está bem escrito, mas choca com o estado da equipa: 409.
            raise HTTPException(status_code=409, detail=str(erro))
        return pokemon_para_dicionario(pokemon)

    @app.post("/equipa/curar")
    def curar() -> list[dict]:
        """POST /equipa/curar: cura a equipa e devolve-a."""
        treinador.curar_equipa()
        return ver_equipa()

    @app.post("/combates", status_code=201)
    def desafiar() -> dict:
        """POST /combates: o treinador desafia o ginásio; devolve o registo do combate, ou 409."""
        try:
            ginasio.combater(treinador)
        except SemPokemonComVida as erro:
            raise HTTPException(status_code=409, detail=str(erro))
        # O asdict passa a dataclass Combate a dicionário, que a FastAPI escreve em JSON.
        return asdict(ginasio.combates[-1])

    @app.get("/combates")
    def historico() -> list[dict]:
        """GET /combates: devolve o histórico dos combates do ginásio."""
        return [asdict(combate) for combate in ginasio.combates]

    return app


# A aplicação que o uvicorn arranca: python -m uvicorn pokedex.api:app
app = criar_aplicacao()
```

A função `criar_aplicacao` cria tudo o que a API guarda em memória, e as cinco rotas. As rotas são funções de dentro, e lembram-se do treinador e do ginásio da chamada em que nasceram. A última linha cria a aplicação do uvicorn, e os testes chamam a função para terem a sua.

O ficheiro `testes/test_api.py` completo:

```python
"""Testes da API do ginásio, o código das aulas de Python avançado.

O TestClient da FastAPI faz os pedidos HTTP à aplicação em memória, sem
servidor nem rede, e devolve a resposta, com o código de estado e o JSON. A
fixture cria uma aplicação nova para cada teste, e por isso nenhum teste vê as
capturas ou os combates de outro.
"""

import pytest
from fastapi.testclient import TestClient

from pokedex.api import criar_aplicacao


@pytest.fixture
def cliente():
    """Devolve um cliente de testes ligado a uma aplicação nova."""
    return TestClient(criar_aplicacao())


def test_a_equipa_comeca_com_dois_pokemon(cliente):
    """GET /equipa responde 200 com o Charmander e o Bulbasaur."""
    resposta = cliente.get("/equipa")

    assert resposta.status_code == 200
    assert [pokemon["nome"] for pokemon in resposta.json()] == ["Charmander", "Bulbasaur"]


def test_capturar_um_pokemon_responde_201_e_junta_o_a_equipa(cliente):
    """POST /equipa com um Pokémon certo responde 201, e ele passa a estar na equipa."""
    resposta = cliente.post("/equipa", json={"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45})

    assert resposta.status_code == 201
    assert resposta.json() == {"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45}
    assert len(cliente.get("/equipa").json()) == 3


def test_um_tipo_que_nao_existe_responde_422(cliente):
    """O Pydantic recusa um tipo fora da lista, e a equipa fica como estava."""
    resposta = cliente.post("/equipa", json={"nome": "Pikachu", "tipo": "Elétrico", "vida": 80, "ataque": 30})

    assert resposta.status_code == 422
    assert len(cliente.get("/equipa").json()) == 2


def test_uma_vida_acima_do_maximo_responde_422(cliente):
    """A vida 151 passa o limite do campo, e o pedido é recusado com 422."""
    resposta = cliente.post("/equipa", json={"nome": "Onix", "tipo": "Fogo", "vida": 151, "ataque": 30})

    assert resposta.status_code == 422


def test_a_setima_captura_responde_409(cliente):
    """Com seis Pokémon na equipa, a captura seguinte responde 409, com a mensagem do treinador."""
    for numero in range(4):
        cliente.post("/equipa", json={"nome": f"Vulpix {numero + 1}", "tipo": "Fogo", "vida": 60, "ataque": 20})

    resposta = cliente.post("/equipa", json={"nome": "Ponyta", "tipo": "Fogo", "vida": 60, "ataque": 20})

    assert resposta.status_code == 409
    assert "não pode capturar Ponyta" in resposta.json()["detail"]


def test_um_combate_responde_201_e_fica_no_historico(cliente):
    """POST /combates faz o combate, e GET /combates mostra-o no histórico."""
    resposta = cliente.post("/combates")

    assert resposta.status_code == 201
    assert resposta.json() == {"desafiante": "Ash", "pokemon_desafiante": "Charmander", "vencedor": "Misty"}
    assert cliente.get("/combates").json() == [resposta.json()]


def test_sem_pokemon_com_vida_o_combate_responde_409(cliente):
    """Depois de a Misty ficar sem Pokémon com vida, o combate seguinte responde 409."""
    codigos = [cliente.post("/combates").status_code for _ in range(4)]

    assert codigos == [201, 201, 201, 409]
```

A fixture `cliente` corre antes de cada teste que a pede e dá-lhe um cliente ligado a uma aplicação nova. Os testes seguem as três partes do tema 05, e a preparação, quando a há, faz-se por pedidos à API.

Pensa antes de continuares: o servidor do uvicorn usa o `app` da última linha do `api.py`, criado uma só vez. Os clientes da página `/docs` partilham, por isso, a mesma equipa. Isso é um erro? A resposta: não. Num servidor, todos os clientes devem ver a mesma equipa, como os jogadores de um mesmo jogo. Só os testes precisam de começar do zero, e por isso só eles chamam o `criar_aplicacao` de cada vez.

## Fase 7: A API é a terceira interface do pacote

Acertas a ficha do pacote, com a versão nova e as dependências da API, e confirmas que as outras duas interfaces continuam a funcionar sobre as mesmas classes. Rever: [A API é a terceira interface do pacote](08-api-com-fastapi.md#a-api-é-a-terceira-interface-do-pacote).

1. No `pyproject.toml`, na secção `[project]`, muda a versão para `"0.8.0"` e a descrição, que passa a dizer a API. Depois da linha do `requires-python`, acrescenta as dependências, com os dois comentários. A secção fica assim:

   ```toml
   [project]
   name = "pokedex"
   version = "0.8.0"
   description = "O ginásio Pokémon das aulas de Python avançado, num pacote com um menu, uma janela e uma API."
   requires-python = ">=3.9"
   # A API precisa da FastAPI e do uvicorn, que o pip instala com o pacote.
   # A Starlette fica abaixo da 1: a 1 avisa que o cliente de testes com o httpx está obsoleto.
   dependencies = ["fastapi", "uvicorn", "starlette<1"]
   ```

   O `pip` lê a lista `dependencies` quando instala o pacote, e instala com ele a FastAPI, o uvicorn e a Starlette. A Starlette fica abaixo da 1, como no passo 5 de [Preparar o projeto](#preparar-o-projeto). Rever: [O `pyproject.toml` é a ficha do pacote](07-pacotes-e-serializacao.md#o-pyprojecttoml-é-a-ficha-do-pacote).

2. Corre o menu do tema 07, a partir da pasta do projeto:

   ```bash
   python -m pokedex.menu
   ```

   Escolhe a opção 1 e depois a 0. O que deves ver: a equipa do Ash, com o Charmander e o Bulbasaur, e `Até à próxima!`. O menu não mudou e não sabe que a API existe.

3. Abre a janela do tema 07, com `python -m pokedex.janela`. O que deves ver: a janela `Pokédex de Ash`, com a lista da equipa e os botões. Fecha-a.

4. Corre todos os testes do projeto:

   ```bash
   python -m pytest
   ```

   O que deves ver:

   ```text
   collected 38 items

   testes/test_api.py .......                                               [ 18%]
   testes/test_ginasio.py ..........                                        [ 44%]
   testes/test_persistencia.py ......                                       [ 60%]
   testes/test_pokemon.py ...............                                   [100%]

   ============================== 38 passed in 0.20s ==============================
   ```

5. Arranca o servidor outra vez, com `python -m uvicorn pokedex.api:app --reload`, e abre `http://127.0.0.1:8000/docs`. O que deves ver: as cinco rotas do contrato. Para o servidor com Ctrl+C.

### Paragem 7

As três interfaces correm sobre as mesmas classes, e os 38 testes passam. No `pyproject.toml`, a secção `[project]` tem os metadados e as dependências, a `[project.scripts]` o comando do menu, a `[tool.setuptools]` a pasta do pacote, e a última a configuração do pytest.

Pensa antes de continuares: que ficheiros da pasta `pokedex` mudaram neste laboratório? A resposta: nenhum dos que vieram do tema 07. Só entrou um ficheiro novo, o `api.py`, e, fora do pacote, mudaram o `pyproject.toml` e a pasta `testes`, com o `test_api.py`. As regras do jogo ficaram onde estavam, e foi por isso que a API não precisou de nenhuma.

## Se alguma coisa falhar

1. Estás na pasta certa? O `pwd` no terminal, ou o `cd` na linha de comandos clássica do Windows, tem de mostrar um caminho que acaba em `ginasio-com-api`. Se mostrar outro, abre a pasta do projeto com `Open Folder...`, e um terminal novo nela.
2. O ambiente está ativo? Procura o `(.venv)` no início da linha do terminal. Num terminal novo, ativa-o outra vez, com o comando do passo 4 de [Preparar o projeto](#preparar-o-projeto).
3. O servidor está a correr, e só um? As fases 1 a 4 precisam dele, e as fases 5 e 6 não. O terminal do servidor fica ocupado e mostra as linhas `INFO`.
4. Guardaste o ficheiro? O `--reload` e o pytest leem os ficheiros como estão no disco.
5. Continuas noutra aula, sem o projeto, ou queres recomeçar numa fase? Faz [Preparar o projeto](#preparar-o-projeto), e depois o que a fase onde recomeças pede:
   - fase 2: cria o `api.py` do passo 1 da fase 1;
   - fase 3: faz os passos 1 a 3 da fase 2;
   - fase 4: faz os passos 1 a 3 da fase 2 e os passos 2 e 3 da fase 3;
   - fase 5: copia o `api.py` da [paragem 4](#paragem-4);
   - fase 6: copia o `api.py` da paragem 4, e faz os passos 1, 3 e 4 da fase 5;
   - fase 7: copia o `api.py` e o `test_api.py` da [paragem 6](#paragem-6), e faz o passo 3 da fase 5.

### `No module named`, `externally-managed-environment` ou `requires the httpx package`

As três mensagens têm a mesma causa: o ambiente não está ativo, ou as bibliotecas não foram instaladas nele. A primeira aparece com o nome do que falta, como `No module named uvicorn`. A segunda é a do `pip`, que recusa instalar no Python do computador. A terceira acaba num `RuntimeError` do `TestClient`, quando falta o httpx. Confirma o `(.venv)` no início da linha do terminal e, se faltar, ativa o ambiente, como no passo 4 de [Preparar o projeto](#preparar-o-projeto). Com o ambiente ativo, faz o passo 5.

### O PowerShell recusa o `Activate.ps1`

No Windows, o PowerShell pode recusar o comando de ativação com uma mensagem que diz que correr scripts está desativado neste sistema, `running scripts is disabled on this system`. Não mudes as definições do computador. Abre no VS Code um terminal da linha de comandos clássica, Command Prompt, na seta ao lado do `+` do painel do terminal, e ativa com `.venv\Scripts\activate.bat`.

### `ModuleNotFoundError: No module named 'pokedex'`, ao arrancar o servidor

O uvicorn procurou o pacote `pokedex` noutra pasta. Confirma a pasta do terminal, como na primeira verificação, e arranca o servidor na pasta do projeto, a que tem as pastas `pokedex` e `testes`.

### `address already in use`, ao arrancar o servidor

Já há um servidor a escutar na porta 8000, quase sempre o teu, noutro terminal. No macOS, a linha é `ERROR:    [Errno 48] error while attempting to bind on address ('127.0.0.1', 8000): address already in use`; com o `--reload`, é mais curta, `ERROR:    [Errno 48] Address already in use`. O número do erro muda no Windows e no Linux. Procura o terminal do servidor que já estava a correr e para-o com Ctrl+C, ou usa esse.

### O browser diz que não consegue ligar-se a `127.0.0.1`

O servidor não está a correr. Arranca-o, como no passo 2 da fase 1, e confirma a linha `Uvicorn running on http://127.0.0.1:8000`.

### A página `/docs` fica em branco

A página vai buscar à internet o aspeto e os botões, e sem internet fica em branco. Confirma a ligação à internet e recarrega a página. Enquanto isso, o browser mostra as rotas `GET`, como `http://127.0.0.1:8000/equipa`, e os testes da fase 5 em diante não precisam da página.

### `{"detail":"Method Not Allowed"}`

Abriste uma rota `POST` na barra de endereços do browser, como `http://127.0.0.1:8000/equipa/curar`. A barra de endereços só faz pedidos `GET`: usa o `Try it out` da página `/docs`.

### Um 422 com `"type": "json_invalid"`

O texto da caixa `Request body` não é JSON válido, e o `msg` diz `JSON decode error`. Acontece quando se escreve um corpo novo sem apagar o que lá estava. Apaga tudo na caixa e escreve um só objeto, entre chavetas, como o do passo 4 da fase 2.

### O servidor não arrancou, ou o pytest diz `ERROR collecting`

O código tem um erro que impede o Python de o ler, e a última linha do traceback diz qual. Com o servidor a correr, o browser fica à espera e não mostra nada; nos testes, o pytest para ao recolher o ficheiro. Lê a última linha:

- `SyntaxError`, com o número da linha: falta um sinal, como os dois pontos de um `def`. Corrige e guarda: o servidor arranca sozinho e responde ao pedido que ficou à espera.
- `IndentationError`, depois do passo 4 da fase 6: uma linha ficou com espaços a mais ou a menos. Dentro do `criar_aplicacao`, as linhas da aplicação, do treinador e do ginásio começam com quatro espaços, como os decoradores e os `def` das rotas. O corpo de cada rota começa com oito. Confere com o ficheiro da [paragem 6](#paragem-6).
- `NameError: name 'Literal' is not defined`: falta a linha `from typing import Literal` nos imports. Assim é no Python 3.9. No 3.14, as anotações só se leem quando fazem falta. O servidor arranca, mas a captura responde 500, e o traceback acaba num `PydanticUserError` que diz `is not fully defined`, "não está todo definido". Confere os imports com os do passo 1 da fase 2.

### `AttributeError: 'FixtureFunctionDefinition' object has no attribute 'post'`

Um teste usa o `cliente` sem o ter como parâmetro, e o nome `cliente` é a própria fixture, e não o cliente que ela devolve. Acrescenta o parâmetro `cliente` a esse teste, como no passo 7 da fase 6.

### `1 warning` no fim dos testes, depois do passo 3 da fase 5

O aviso da anyio, `The anyio.abc.BlockingPortal alias is deprecated`, quer dizer que a secção do `pyproject.toml` não está como a do passo. Confirma que a guardaste e que o texto entre aspas está igual, letra a letra. Se o aviso é outro, `StarletteDeprecationWarning: Using httpx with starlette.testclient is deprecated`, tens a Starlette 1: instala outra vez com o comando do passo 5 de [Preparar o projeto](#preparar-o-projeto), que pede a versão abaixo da 1.

## Desafios

Copia as pastas `pokedex` e `testes` e o `pyproject.toml` para uma pasta nova, `ginasio-desafios`, ao lado da `ginasio-com-api`, sem a pasta `.venv`. Abre a pasta nova no VS Code e prepara lá o ambiente, com os passos 3 a 5 de [Preparar o projeto](#preparar-o-projeto). A `ginasio-com-api` fica como no fim da fase 7.

1. Libertar um Pokémon. Acrescenta a rota `DELETE /equipa/{posicao}`, que liberta o Pokémon dessa posição da equipa, a contar de 1, e responde 200 com a equipa que fica. Uma posição que não existe responde 404. Um treinador nunca fica sem Pokémon: libertar o último responde 409, com uma mensagem. Esta é uma regra do jogo, e por isso fica no domínio: num método `libertar` do `Treinador` e numa exceção nova do `erros.py`, a `UltimoPokemon`. O menu e a janela também a podiam usar. Escreve os testes da regra no `testes/test_ginasio.py` e os da rota no `testes/test_api.py`.

   Pista: o `DELETE` é mais um método do HTTP, e a aplicação tem o decorador `app.delete`, como tem o `app.get`. Lê no guia [Um parâmetro no caminho](08-api-com-fastapi.md#um-parâmetro-no-caminho). Decide quem confirma que a posição existe, a rota ou a classe, e porquê.

2. O 409 no contrato. A página `/docs` mostra, em `Responses`, o 201 e o 422 da captura, e não mostra o 409, porque o código não o declara. Faz a página mostrar o 409 do `POST /equipa` e do `POST /combates`, cada um com uma descrição em português. Escreve um teste que lê o `/openapi.json` com o cliente e confirma que os dois caminhos têm a resposta 409.

   Pista: o decorador de uma rota aceita um argumento `responses`, um dicionário com o código e a descrição de cada resposta. Procura-o na página [Additional Responses in OpenAPI](https://fastapi.tiangolo.com/advanced/additional-responses/) da documentação da FastAPI.

3. A equipa guardada. A API passa a usar o ficheiro da equipa do menu, o `equipa.json`. Carrega-o ao arrancar, se ele existir, e tem uma rota `POST /equipa/guardar` que grava a equipa nele. Confirma com as duas interfaces: captura um Pokémon na página `/docs`, guarda, para o servidor e abre o menu, que mostra o Pokémon na opção 1. Os testes da API não podem depender do `equipa.json` da pasta do projeto, e continuam todos a passar.

   Pista: o `criar_aplicacao` pode receber o caminho do ficheiro como parâmetro. A fixture `tmp_path`, que os testes da persistência usam, dá a cada teste uma pasta nova e vazia.

## Antes de terminares

- [ ] O `pokedex/api.py` e o `testes/test_api.py` estão como na [paragem 6](#paragem-6).
- [ ] O `pyproject.toml` tem a secção `[project]` do passo 1 da fase 7 e a secção do pytest do passo 3 da fase 5.
- [ ] `python -m pytest` diz `38 passed`, sem avisos.
- [ ] O servidor arranca com `python -m uvicorn pokedex.api:app --reload`, e a página `/docs` mostra as cinco rotas.
- [ ] O menu e a janela do tema 07 continuam a funcionar.
- [ ] Entregaste ao professor o `pokedex/api.py` e o `testes/test_api.py`, conforme ele indicar.

![Rodapé](../../imagens/rodape.png)
