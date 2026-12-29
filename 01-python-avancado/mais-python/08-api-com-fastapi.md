![Cabeçalho](../../imagens/cabecalho.png)

# Web e API Python com FastAPI

Neste guia, o ginásio Pokémon passa a responder a outros programas, pela web: uma API que mostra a equipa, captura Pokémon e faz combates, com pedidos HTTP. Escreves a API com a FastAPI, sobre o pacote `pokedex`, sem mudar as classes do jogo. No fim, testas a API com o pytest, sem servidor.

Este guia usa o pacote e o ambiente virtual do guia 07, as anotações de tipo do guia 02 e as exceções e as fixtures dos guias 04 e 05. Rever: [Um ambiente virtual isola as dependências](07-pacotes-e-serializacao.md#um-ambiente-virtual-isola-as-dependências), [Uma anotação não é uma validação](02-python-idiomatico-e-contratos.md#uma-anotação-não-é-uma-validação), [As exceções do ginásio](../04-excecoes-depuracao-e-logging.md#as-exceções-do-ginásio) e [Uma fixture prepara o que vários testes repetem](../05-testes-com-pytest.md#uma-fixture-prepara-o-que-vários-testes-repetem). Para praticar: [laboratório](08-api-com-fastapi-laboratorio.md) e [ficha de exercícios](08-api-com-fastapi-exercicios.md).

## Neste guia

1. [Parte 1: O cliente, o servidor e o contrato](#parte-1-o-cliente-o-servidor-e-o-contrato)
2. [Parte 2: A primeira API com a FastAPI](#parte-2-a-primeira-api-com-a-fastapi)
3. [Parte 3: Receber dados com validação](#parte-3-receber-dados-com-validação)
4. [Parte 4: Erros e respostas](#parte-4-erros-e-respostas)
5. [Parte 5: Testar a API](#parte-5-testar-a-api)
6. [Parte 6: Parâmetros, dados e outras ferramentas](#parte-6-parâmetros-dados-e-outras-ferramentas)
7. [Exemplo guiado: o primeiro da equipa, do contrato ao teste](#exemplo-guiado-o-primeiro-da-equipa-do-contrato-ao-teste)

## Parte 1: O cliente, o servidor e o contrato

### Uma API é uma interface para programas

O ginásio já tem duas interfaces: o menu no terminal e a janela do tkinter. As duas precisam de uma pessoa sentada ao computador onde o programa corre. Imagina agora uma aplicação de telemóvel da liga Pokémon que quer mostrar a equipa do Ash. Ela não consegue escrever opções no teu menu nem carregar nos botões da tua janela.

Uma **API**, do inglês Application Programming Interface, "interface de programação de aplicações", é uma interface feita para outros programas, e não para pessoas. O programa de fora não carrega em botões: envia um pedido, com o que quer, e recebe uma resposta, com dados que sabe ler. Quando os pedidos e as respostas viajam pela rede, como na web, o programa que os atende chama-se um **serviço web**, em inglês webservice.

A API do ginásio vai ser a terceira interface do pacote `pokedex`. Como o menu e a janela, não tem regras do jogo: recebe o pedido, chama os métodos das classes e devolve o resultado. A diferença está em quem pergunta e na forma da resposta. O menu escreve linhas para uma pessoa ler; a API devolve dados que um programa consegue usar.

### O cliente pede e o servidor responde

Numa conversa pela rede, há sempre um lado que pede e um lado que responde. O browser, quando escreves um endereço, é o lado que pede.

O **cliente** é o programa que envia o pedido e espera pela resposta: o browser, uma aplicação de telemóvel ou outro programa em Python. O **servidor** é o programa que fica à espera de pedidos e responde a cada um. A língua comum dos dois, na web, é o HTTP, do inglês HyperText Transfer Protocol, "protocolo de transferência de hipertexto". São as regras que dizem como se escreve um pedido e uma resposta.

```mermaid
sequenceDiagram
    participant C as Cliente (o browser)
    participant S as Servidor (a API do ginásio)
    C->>S: pedido: GET /equipa
    S->>S: chama os métodos do pacote pokedex
    S-->>C: resposta: 200 OK, com a equipa em JSON
```

O cliente envia o pedido, o servidor faz o trabalho com as classes do pacote, e a resposta volta ao cliente. O cliente não vê as classes: só vê o pedido que enviou e a resposta que recebeu.

### O endereço diz o computador e a porta

No mesmo computador podem correr vários servidores ao mesmo tempo. O endereço que o browser abre tem de dizer em que computador está o servidor, e qual deles é.

Nas aulas, o cliente e o servidor correm no mesmo computador. O endereço `127.0.0.1` quer dizer "este computador", e é por ele que o browser chega ao servidor que lançaste no terminal. Ninguém de fora lhe consegue chegar. Em `http://127.0.0.1:8000`, o número depois dos dois pontos é a **porta**: o número que distingue os servidores que correm no mesmo computador. O servidor deste tema escuta na porta 8000.

### Um pedido HTTP tem um método e um caminho

O servidor do ginásio vai saber fazer várias coisas: mostrar a equipa, capturar um Pokémon, fazer um combate. Cada pedido tem de dizer qual delas quer, e com que dados.

Um **pedido HTTP** é a mensagem que o cliente envia. A primeira linha diz o método, o caminho e a versão do HTTP. O **método** é a palavra que diz o tipo de pedido: `GET` para ler, sem mudar nada, e `POST` para enviar dados ou pedir uma ação que muda alguma coisa. O caminho é a parte do endereço que vem depois do computador e da porta, como `/equipa`.

Quando o browser abre `http://127.0.0.1:8000/equipa`, envia este pedido, com mais algumas linhas que aqui não aparecem:

```text
GET /equipa HTTP/1.1
Host: 127.0.0.1:8000
```

A barra de endereços do browser só envia pedidos `GET`. Para um `POST`, é preciso outro cliente, um programa que saiba escrever o pedido com o método e os dados.

O mesmo caminho pode ter métodos diferentes, com significados diferentes. Na API do ginásio, `GET /equipa` lê a equipa, e `POST /equipa` captura um Pokémon novo.

### A resposta traz um código de estado

O cliente precisa de saber, antes de ler mais nada, se o pedido correu bem. E, se correu mal, se a culpa foi dele ou do servidor.

A **resposta HTTP** é a mensagem que o servidor devolve. A primeira linha tem o **código de estado**, um número de três algarismos que resume o que aconteceu, seguido de umas palavras em inglês que dizem o mesmo:

```text
HTTP/1.1 200 OK
```

O primeiro algarismo diz a família. Um código que começa por 2 quer dizer sucesso, por 4 um problema do pedido, e por 5 um problema do servidor. Estes são os que aparecem neste tema:

| Código | Palavras em inglês | Quer dizer, na API do ginásio |
| --- | --- | --- |
| 200 | OK | Correu bem, como ver a equipa ou curá-la |
| 201 | Created | Correu bem e ficou guardada uma coisa nova, como um Pokémon capturado |
| 404 | Not Found | Não há nada neste caminho |
| 405 | Method Not Allowed | O caminho existe, mas não com este método |
| 409 | Conflict | O pedido está bem escrito, mas choca com o estado do jogo, como a equipa cheia |
| 422 | Unprocessable Content | Os dados do pedido não cumprem as regras, como uma vida de 151 |
| 500 | Internal Server Error | O servidor falhou a meio, por um erro no código |

Com um Python mais antigo, como o 3.9, o 422 aparece com as palavras `Unprocessable Entity`. O número é o mesmo, e é o número que conta.

### O JSON viaja no corpo

Um código de estado diz se correu bem, mas não traz a equipa. Os dados precisam de ir numa forma que o servidor em Python escreva e que um cliente noutra linguagem consiga ler.

O **corpo** é a parte da mensagem que leva os dados, a seguir a uma linha em branco. Antes dela vêm os **cabeçalhos**, uma linha por informação sobre a mensagem, como o tipo do corpo. Nas APIs deste tema, o corpo é JSON, o mesmo texto que o pacote já usa para guardar a equipa num ficheiro. O cabeçalho `content-type: application/json` avisa que o corpo é JSON.

Esta é a resposta ao `GET /equipa`, sem as linhas de cabeçalho que não interessam aqui:

```text
HTTP/1.1 200 OK
content-type: application/json

[{"nome":"Charmander","tipo":"Fogo","vida":90,"ataque":40},{"nome":"Bulbasaur","tipo":"Planta","vida":110,"ataque":25,"regeneracao":20}]
```

O corpo é uma lista, com um objeto por Pokémon, igual ao que o `pokemon_para_dicionario` devolve, escrito em JSON. Um pedido `POST` também pode levar corpo. É assim que o cliente envia os dados do Pokémon a capturar:

```text
POST /equipa HTTP/1.1
Host: 127.0.0.1:8000
Content-Type: application/json

{"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45}
```

O JSON é só texto, e por isso qualquer linguagem o lê: uma aplicação de telemóvel, uma página web ou outro programa em Python.

### O contrato diz o que cada rota recebe e responde

Quem escreve o cliente e quem escreve o servidor podem ser pessoas diferentes, em dias diferentes. Para os dois programas se entenderem, têm de combinar antes o que se pede, como se pede e o que volta.

Uma **rota** é a combinação de um método e de um caminho, como `POST /equipa`, a que o servidor sabe responder. O **contrato** da API é a lista das rotas, com o que cada uma recebe, o que responde quando corre bem e como recusa. É o mesmo que o contrato de um método, com a docstring e as anotações, mas para quem está do outro lado da rede.

O contrato escreve-se antes do código. O da API do ginásio é este:

| Rota | O que recebe | Quando corre bem | Quando recusa |
| --- | --- | --- | --- |
| `GET /equipa` | Nada | 200, com a lista da equipa | Não recusa |
| `POST /equipa` | Um Pokémon em JSON, no corpo | 201, com o Pokémon capturado | 422, com dados errados; 409, com a equipa cheia |
| `POST /equipa/curar` | Nada | 200, com a equipa curada | Não recusa |
| `POST /combates` | Nada | 201, com o registo do combate | 409, sem Pokémon com vida |
| `GET /combates` | Nada | 200, com o histórico dos combates | Não recusa |

Com esta tabela, quem escreve o cliente já sabe tudo o que precisa: que pedidos pode fazer e que respostas tem de tratar. O resto deste guia constrói o servidor que cumpre este contrato.

## Parte 2: A primeira API com a FastAPI

### A FastAPI liga um caminho a uma função

Escrever um servidor de raiz obrigava a ler o texto dos pedidos, separar o método do caminho e escrever as respostas à mão. É trabalho repetido, igual em todas as APIs.

A **FastAPI** é uma biblioteca de Python para fazer APIs. Faz a parte do HTTP e deixa-te escrever só o que é teu: uma função para cada rota. Como o pytest, não vem com o Python. É uma dependência, e instala-se no ambiente virtual do projeto, como no laboratório.

A regra é esta: cria-se um objeto `FastAPI`, a aplicação, e cada rota é uma função com um decorador da aplicação por cima. O decorador diz o método e o caminho. O que a função devolve, a FastAPI escreve em JSON, no corpo da resposta. Esta é a primeira versão do ficheiro `pokedex/api.py`, com uma só rota, sem a docstring do início:

```python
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

Lê-se de cima para baixo. A aplicação chama-se `app`, e o `title` é o nome dela, que vais ver mais à frente, na página `/docs`. O treinador é o Ash do `criar_ash` do menu, criado uma vez, quando o módulo é importado, e fica em memória enquanto o servidor correr. O `@app.get("/equipa")` recebe a função `ver_equipa` e guarda-a como a função da rota `GET /equipa`, como faz a arroba de qualquer decorador. Rever: [O que faz a arroba](../03-objetos-e-composicao.md#o-que-faz-a-arroba).

A função não se chama aqui: é a FastAPI que a chama, sempre que chegar um pedido a essa rota, como o tkinter chama a função de um botão. Rever: [Um botão recebe o método, sem parênteses](07-pacotes-e-serializacao.md#um-botão-recebe-o-método-sem-parênteses). A função percorre o treinador e devolve uma lista de dicionários, com o `pokemon_para_dicionario`. A anotação `-> list[dict]` diz à FastAPI o que a rota devolve, e ela confirma-o antes de responder.

### O uvicorn põe a aplicação a escutar

O `api.py` só define a aplicação. Corrido como um programa, não faz nada que se veja: falta quem fique à espera dos pedidos e os entregue à aplicação.

O **uvicorn** é o servidor: o programa que fica a escutar os pedidos que chegam e os entrega à aplicação da FastAPI. Também se instala no ambiente. Por omissão, escuta na porta 8000.

Corre-se a partir da pasta do projeto, com o ambiente ativo. O `pokedex.api:app` diz onde está a aplicação: no módulo `pokedex.api`, com o nome `app`. O `--reload` reinicia o servidor sempre que guardas um ficheiro:

```bash
python -m uvicorn pokedex.api:app --reload
```

```text
INFO:     Will watch for changes in these directories: ['/Users/.../ginasio-com-api']
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [32822] using StatReload
INFO:     Started server process [32825]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

O terminal fica ocupado: o servidor está a correr e não volta à linha de comandos. A segunda linha diz onde ele escuta, `http://127.0.0.1:8000`, e como se para: com Ctrl+C, no terminal. Os números entre parênteses retos são os números dos processos, e mudam de vez para vez.

```mermaid
flowchart LR
    browser["browser, o cliente"] -- "GET /equipa, na porta 8000" --> uvicorn["uvicorn, o servidor"]
    uvicorn --> app["app, a aplicação da FastAPI"]
    app --> rota["ver_equipa"]
    rota --> pacote["Treinador e Pokémon do pacote pokedex"]
```

O pedido chega ao uvicorn, que o entrega à aplicação. A aplicação escolhe a função da rota, e a função usa as classes do pacote. A resposta faz o caminho ao contrário.

Com o servidor a correr, o browser abre `http://127.0.0.1:8000/equipa` e mostra o JSON da equipa. No terminal do servidor aparece uma linha por pedido, com o método, o caminho e o código de estado:

```text
INFO:     127.0.0.1:54901 - "GET /equipa HTTP/1.1" 200 OK
```

Os `print` do jogo, como os ataques de um combate, também aparecem nesse terminal. É lá que corre o programa, e não no browser.

### A página /docs mostra o contrato

O contrato estava numa tabela escrita à mão. Se alguém acrescentar uma rota e esquecer a tabela, os dois deixam de concordar.

A FastAPI escreve sozinha a descrição da API, a partir das rotas, das anotações e das docstrings. Essa descrição segue o **OpenAPI**, uma forma comum de descrever APIs em JSON, que muitos programas sabem ler. Está no caminho `/openapi.json`. Para pessoas, a FastAPI mostra a mesma descrição numa página, em `/docs`, com o aspeto da ferramenta Swagger UI.

Abre `http://127.0.0.1:8000/docs` com o servidor a correr. A página mostra o título da aplicação e uma linha por rota, com o método e o caminho. Ao lado vem um resumo feito a partir do nome da função: `Ver Equipa`, para o `ver_equipa`. Ao clicar numa linha, ela abre-se e mostra a docstring da função.

A página serve também de cliente. Numa rota aberta, o botão `Try it out` deixa preparar um pedido, e o botão `Execute` envia-o. Por baixo aparecem o código de estado, em `Code`, o corpo da resposta, em `Response body`, e os cabeçalhos, em `Response headers`. A página mostra também o comando `curl` que faria o mesmo pedido, para quem prefere o terminal.

### A API é a terceira interface do pacote

Seria fácil escrever as regras do jogo nas rotas, com um `if` a contar os Pokémon da equipa antes de capturar. Com o menu e a janela, a regra ficava escrita três vezes. Rever: [O menu só pergunta e mostra](07-pacotes-e-serializacao.md#o-menu-só-pergunta-e-mostra).

O `api.py` é mais um módulo do pacote `pokedex`, ao lado do `menu.py` e do `janela.py`, e importa os outros com imports relativos, com um ponto. A regra das interfaces continua: a interface só recebe, chama e mostra, e as regras ficam no domínio. A API recebe pedidos e devolve JSON, em vez de perguntar e escrever linhas, mas não decide nada do jogo.

```mermaid
flowchart TB
    menu["menu.py: pergunta e escreve linhas"] --> dominio["domínio: Pokemon, Treinador, Ginasio e as exceções"]
    janela["janela.py: botões e uma lista"] --> dominio
    api["api.py: pedidos e respostas HTTP"] --> dominio
```

As três interfaces chamam as mesmas classes. Uma mudança numa regra, como o tamanho máximo da equipa, faz-se num só sítio, e as três passam a cumpri-la. A mesma captura, vista nas três:

| | No menu | Na janela | Na API |
| --- | --- | --- | --- |
| Quem pede | O jogador, com a opção 2 | O jogador, com o botão "Capturar" | Um programa, com `POST /equipa` |
| Como chegam os dados | Com o `input` | Nos campos | Em JSON, no corpo do pedido |
| Quem captura | O `Treinador` | O `Treinador` | O `Treinador` |
| A sétima captura | A linha `Recusado:` e a mensagem | A mensagem na etiqueta | Uma resposta com um código e a mensagem |

## Parte 3: Receber dados com validação

### O corpo de um POST chega como JSON

Para capturar, o cliente envia no corpo os dados do Pokémon. Mas o cliente pode ser qualquer programa, escrito por qualquer pessoa, e pode enviar qualquer coisa: uma vida `"muita"`, um tipo `"Elétrico"` ou um Pokémon sem ataque.

No pacote, os dados que vêm de um ficheiro passam pelo `pokemon_de_dicionario`, que confirma o tipo de cada campo e lança `DadosInvalidos`. Para o corpo de um pedido, o problema é o mesmo: nada do que chega de fora se aceita sem ser verificado. Escrever essas verificações à mão em cada rota era repetir esse trabalho, uma vez por rota.

A FastAPI resolve isto com uma classe que descreve o corpo, campo a campo. A rota recebe um objeto dessa classe, já verificado, ou nem chega a correr.

### Um modelo do Pydantic descreve o corpo

Uma anotação como `vida: int` é só informação para quem lê: o Python guarda-a e não a confirma. Para o corpo de um pedido, queremos que alguém a confirme mesmo.

O **Pydantic** é uma biblioteca que lê as anotações de uma classe e verifica os dados quando o programa corre: é uma validação em execução, como o set da vida. A FastAPI instala-o com ela. Um **modelo** do Pydantic é uma classe que herda de `BaseModel`, importada com `from pydantic import BaseModel`, e que tem um campo por dado, cada um com a sua anotação, como numa dataclass.

A regra é esta: escreve-se o modelo e põe-se como anotação de um parâmetro da função da rota. A FastAPI lê o JSON do corpo, cria um objeto do modelo e entrega-o à função nesse parâmetro. Na rota, os campos leem-se como atributos: `novo.nome`, `novo.vida`.

```python
class PokemonNovo(BaseModel):
    """O corpo de um pedido de captura, com a regra de cada campo."""

    nome: str
    tipo: str
    vida: int
    ataque: int
    regeneracao: int = 0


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

Este modelo é uma primeira versão, mais simples do que o do pacote. O `regeneracao: int = 0` tem um valor por omissão: um corpo sem esse campo é aceite, e o campo fica com 0. A rota escolhe a classe pelo tipo e pede ao treinador que capture, e é o treinador que aplica as regras da captura. O `status_code=201` dá o código da resposta quando a captura corre bem.

Com este modelo, um corpo com `"vida": "muita"` já é recusado, porque `"muita"` não é um inteiro. Um corpo sem o campo `ataque` também.

### Literal e Field: as regras de cada campo

O modelo da secção anterior confirma os tipos, e não chega. Um corpo com `"tipo": "Elétrico"` é aceite, porque `"Elétrico"` é um texto. O `if` da rota não o reconhece, cai no `else`, e o Pokémon é capturado como `Fogo`, sem ninguém dar por isso.

Um campo pode ter regras além do tipo. O `Literal`, do módulo `typing`, diz os únicos valores aceites: `Literal["Fogo", "Água", "Planta"]` aceita esses três textos e mais nenhum. O `Field`, do Pydantic, dá os limites de cada campo, com estes nomes:

| No `Field` | Quer dizer | Exemplo |
| --- | --- | --- |
| `ge` | maior ou igual a | `ge=1`: pelo menos 1 |
| `le` | menor ou igual a | `le=150`: no máximo 150 |
| `min_length` | um texto com, pelo menos, este comprimento | `min_length=1`: não vazio |
| `max_length` | um texto com, no máximo, este comprimento | `max_length=30` |
| `default` | o valor quando o campo não vem | `default=0` |

O modelo do pacote, no `pokedex/api.py`, é este:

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

Os limites da vida e do ataque não se escrevem à mão: são as constantes `VIDA_MAXIMA`, `ATAQUE_MINIMO` e `ATAQUE_MAXIMO`, importadas do `pokemon.py`, as mesmas que as propriedades do `Pokemon` usam. Se o jogo mudar a vida máxima, muda-a num só sítio, e a API passa a recusar o valor novo. A vida começa em 1, e não em 0, porque não faz sentido capturar um Pokémon já KO. Com o `Literal`, o `else` da rota só recebe o `Fogo`, e um tipo que não existe nem lá chega.

Os casos que mostram onde ficam os limites, com o corpo `{"nome": "Vulpix", "tipo": "Fogo", "vida": 60, "ataque": 20}` e uma só mudança em cada linha:

| O que muda no corpo | Resposta | Porquê |
| --- | --- | --- |
| A vida `1`, ou a vida `150` | 201 | O `ge` e o `le` aceitam o próprio limite |
| A vida `0`, ou a vida `151` | 422 | Já passam do limite, um para cada lado |
| O nome `""` | 422 | O `min_length=1` pede, pelo menos, um carácter |
| O tipo `"fogo"` | 422 | O `Literal` compara o texto inteiro, com a maiúscula |
| Sem o `ataque` | 422 | O campo não tem um valor por omissão |
| Com `"regeneracao": 30` | 201 | O valor cumpre o modelo, mas a rota só o usa nas plantas |
| Com um campo a mais, `"nivel": 5` | 201 | O Pydantic, por omissão, ignora os campos que o modelo não tem |

<details>
<summary>Para ires mais longe: o "60" que passa</summary>

Um corpo com `"vida": "60"`, com aspas, é aceite, e o Pokémon fica com 60 de vida. O Pydantic, por omissão, é tolerante: converte um texto que só tem algarismos num inteiro. Um `"vida": 60.5` é recusado, porque tem parte decimal, e o `"muita"` também. O `pokemon_de_dicionario` do pacote é mais exigente e recusa o `"60"`, porque confirma os inteiros com o `type`. O Pydantic tem um modo estrito, que recusa as conversões, e que este tema não usa.

</details>

### O 422 chega antes da rota

Falta saber o que recebe o cliente quando o corpo não cumpre o modelo, e o que acontece à equipa.

Quando o corpo não cumpre o modelo, a FastAPI responde 422 e não chama a função da rota. A equipa fica como estava, porque o código que a muda nem correu. O corpo da resposta tem uma lista `detail`, com um objeto por campo que falhou. Para um corpo com `"tipo": "Elétrico"`, a página `/docs` mostra este corpo:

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

Lê-se pelo `loc` e pelo `msg`. O `loc`, de location, "localização", diz onde está o problema: no corpo, `body`, no campo `tipo`. O `msg` diz o que falhou, em inglês: "o valor devia ser 'Fogo', 'Água' ou 'Planta'". Com a vida 151, o `msg` é `Input should be less than or equal to 150`, "devia ser menor ou igual a 150". Num corpo sem a vida e sem o ataque, a lista tem dois objetos, cada um com `Field required`, "campo obrigatório".

O `Pokemon` e a API tratam a vida 151 de formas diferentes. O set da vida corrige-a para 150, sem erro: dentro do jogo, garante que a vida nunca passa do máximo. A API recusa-a com 422: na entrada, o cliente fica a saber que os seus dados estavam errados, em vez de receber um Pokémon diferente do que pediu.

## Parte 4: Erros e respostas

### Uma exceção que ninguém apanha dá 500

O modelo trata dos dados mal escritos. Mas há pedidos bem escritos que o jogo recusa. Com seis Pokémon na equipa, um sétimo `POST /equipa` com dados certos passa o modelo, e o `treinador.capturar` lança `EquipaCheia`.

Se a rota não a apanhar, a exceção sai da função, e o servidor responde 500, com o corpo `Internal Server Error`. O servidor não para: a falha fica só nesse pedido. No terminal do uvicorn aparece um traceback comprido. A linha antes dele fala de ASGI, o nome da forma como o uvicorn e a aplicação falam um com o outro:

```text
INFO:     127.0.0.1:54964 - "POST /equipa HTTP/1.1" 500 Internal Server Error
ERROR:    Exception in ASGI application
Traceback (most recent call last):
  ...
pokedex.erros.EquipaCheia: Ash já tem 6 Pokémon e não pode capturar Squirtle.
```

O traceback tem muitos andares da FastAPI pelo meio, e lê-se de baixo para cima. A última linha diz a exceção. O andar logo acima é o do `ginasio.py`, com o `raise` do treinador, e o anterior é o do `api.py`, com a linha da rota que chamou o `capturar`. O cliente não vê nada disto: só recebe o 500, que diz que o servidor falhou, e não fica a saber que a equipa está cheia.

### Uma recusa do jogo passa a 409

O 500 diz que o servidor falhou, quando ele fez o que devia: o jogo recusou a sétima captura. Falta transformar a exceção do jogo numa resposta que o cliente perceba.

A FastAPI tem uma exceção própria, a **`HTTPException`**, que vira uma resposta: lançada numa rota, a FastAPI responde com o `status_code` e o `detail` que ela leva. A regra é esta: a rota apanha a exceção do domínio, com o `try` e o `except`. No `except`, lança uma `HTTPException` com o código certo e a mensagem do domínio. Rever: [Apanhar a recusa: try, except e else](../04-excecoes-depuracao-e-logging.md#apanhar-a-recusa-try-except-e-else). No `pokedex/api.py`, a captura fica assim:

```python
    try:
        treinador.capturar(pokemon)
    except EquipaCheia as erro:
        # O pedido está bem escrito, mas choca com o estado da equipa: 409.
        raise HTTPException(status_code=409, detail=str(erro))
    return pokemon_para_dicionario(pokemon)
```

O `str(erro)` é a mensagem que o treinador escreveu no `raise`, e a sétima captura passa a responder `409 Conflict`, com o corpo `{"detail":"Ash já tem 6 Pokémon e não pode capturar Squirtle."}`. A `HTTPException` também pode ser lançada numa função que a rota chama: sobe pelas chamadas, como qualquer exceção, até chegar à FastAPI.

A escolha entre 422 e 409 segue uma pergunta: o pedido podia ser aceite noutro momento? Uma vida de 151 nunca é aceite, e o modelo responde 422. Um Pokémon certo é aceite com cinco na equipa e recusado com seis: o pedido choca com o estado, e a rota responde 409, conflito.

```mermaid
flowchart LR
    pedido["pedido POST /equipa"] --> pydantic{"o corpo cumpre o modelo?"}
    pydantic -- "não" --> r422["422, e a rota não corre"]
    pydantic -- "sim" --> rota["função da rota"]
    rota --> dominio{"o domínio aceita?"}
    dominio -- "sim" --> r201["201, ou 200 numa rota que não guarda nada novo"]
    dominio -- "não, e a rota apanha a exceção" --> r409["409, com a mensagem"]
    dominio -- "não, e ninguém apanha a exceção" --> r500["500, Internal Server Error"]
```

O diagrama mostra o percurso de um pedido. O Pydantic verifica o corpo primeiro, e um corpo errado volta logo com 422. Se passar, a rota chama o domínio. Uma recusa do domínio que a rota apanha volta com 409; uma que ninguém apanha, com 500. Sem recusa, volta o 201 ou o 200.

O mesmo percurso, com cinco pedidos `POST /equipa`. A coluna "A rota corre?" é a que separa o 422 dos outros:

| O corpo e a equipa | O modelo | A rota corre? | O treinador | Resposta | A equipa fica com |
| --- | --- | --- | --- | --- | --- |
| Um Squirtle certo, com dois na equipa | Aceita | Sim | Captura | 201 | 3 |
| O tipo `"Elétrico"`, com dois na equipa | Recusa | Não | Não chega a saber | 422 | 2 |
| Uma vida de 151, com seis na equipa | Recusa | Não | Não chega a saber | 422 | 6 |
| Um Squirtle certo, com seis na equipa | Aceita | Sim | Lança `EquipaCheia`, e a rota apanha-a | 409 | 6 |
| O mesmo, numa rota sem o `try` | Aceita | Sim | Lança `EquipaCheia`, e ninguém a apanha | 500 | 6 |

A terceira linha tem dois problemas, e a resposta é 422: o modelo vem primeiro, e o treinador nem é chamado.

### 201 quando fica uma coisa nova

Uma captura que corre bem e uma cura que corre bem não são a mesma coisa para quem as pede. A captura deixou na equipa um Pokémon que não estava lá; a cura só mudou a vida dos que já lá estavam.

Por omissão, a FastAPI responde 200. O parâmetro `status_code` do decorador muda o código das respostas que correm bem: `@app.post("/equipa", status_code=201)`. Nas rotas deste tema, a resposta é 201 quando o pedido deixa guardada uma coisa nova, como um Pokémon ou o registo de um combate, e 200 nos outros casos. Um 409 ou um 422 têm o seu código, venha de onde vier.

### O registo do combate volta com asdict

O `POST /combates` tem de devolver o registo do combate que acabou de acontecer. O registo é um objeto `Combate`, uma dataclass, e o JSON não conhece objetos: só textos, números, booleanos, listas e dicionários.

O `asdict`, do módulo `dataclasses`, recebe um objeto de uma dataclass e devolve um dicionário com os seus campos. A regra do combate já existe no domínio: o `ginasio.combater(treinador)` faz o combate, guarda o registo e lança `SemPokemonComVida` quando não pode haver combate. O `ginasio` cria-se por baixo do `treinador`, com `ginasio = criar_ginasio()`, outra função do menu. A rota só chama, traduz a recusa e devolve o registo:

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
```

A função não tem parâmetros, porque o pedido não leva corpo: quem desafia é sempre o treinador da aplicação. O `ginasio.combates[-1]` é o último registo do histórico, o do combate que acabou de acontecer, passado a dicionário. O corpo da resposta fica `{"desafiante":"Ash","pokemon_desafiante":"Charmander","vencedor":"Misty"}`.

Sem o `asdict`, a rota devolvia o objeto `Combate`, e a resposta era um 500. A anotação `-> dict` diz à FastAPI o que a rota devolve, e ela confirma-o antes de responder: o terminal mostra `ResponseValidationError`, com `Input should be a valid dictionary`, "devia ser um dicionário". Aqui, ao contrário do que acontece num programa normal, a anotação é confirmada, porque é a FastAPI que a lê.

## Parte 5: Testar a API

### O TestClient faz pedidos sem servidor

Experimentar a API na página `/docs` funciona, mas é uma comparação à mão. É preciso arrancar o servidor, clicar, ler o código e o corpo, e repetir tudo a cada mudança.

O **`TestClient`**, da FastAPI, é um cliente que faz os pedidos HTTP diretamente à aplicação, em memória, sem servidor nem rede. Usa a biblioteca httpx, que se instala no ambiente, como as outras. Cria-se com a aplicação, e tem um método por método do HTTP: `get` e `post`. O `post` recebe o corpo no argumento `json`, como um dicionário de Python. A resposta tem o código em `status_code`, e o método `json()` devolve o corpo já convertido em listas e dicionários.

Os três clientes deste tema, lado a lado:

| Cliente | Precisa do servidor a correr? | Faz pedidos `POST`? | Serve para |
| --- | --- | --- | --- |
| A barra de endereços do browser | Sim | Não | Ver uma rota `GET` |
| A página `/docs` | Sim | Sim | Experimentar as rotas à mão |
| O `TestClient` | Não | Sim | Confirmar as rotas, sempre da mesma forma |

Um teste da API tem as três partes de qualquer teste: prepara o cliente, faz um pedido e confirma o código e o corpo.

```python
from fastapi.testclient import TestClient

from pokedex.api import app

cliente = TestClient(app)


def test_capturar_um_pokemon_responde_201_e_junta_o_a_equipa():
    """POST /equipa com um Pokémon certo responde 201, e ele passa a estar na equipa."""
    resposta = cliente.post("/equipa", json={"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45})

    assert resposta.status_code == 201
    assert resposta.json() == {"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45}
    assert len(cliente.get("/equipa").json()) == 3
```

O teste confirma o código, o corpo e o efeito: depois da captura, a equipa tem três. O servidor do uvicorn não precisa de estar a correr, e os testes correm-se com `python -m pytest`, a partir da pasta do projeto. O pytest guarda os `print` dos combates, e só os mostra quando um teste falha.

Quando uma rota deixa escapar uma exceção, o `TestClient` não responde 500: lança a própria exceção dentro do teste. Um teste da sétima captura, com a rota sem o `try`, falha com `pokedex.erros.EquipaCheia`, e o traceback aponta a linha da rota. É mais fácil de investigar do que um 500.

### Uma aplicação nova para cada teste

Na secção anterior, a aplicação cria-se uma vez, no `api.py`, e o cliente uma vez, no início do ficheiro de testes. Acrescenta a esse ficheiro um teste que confirma que um tipo que não existe é recusado e que a equipa fica com dois:

```python
def test_um_tipo_que_nao_existe_responde_422():
    """O Pydantic recusa um tipo fora da lista, e a equipa fica como estava."""
    resposta = cliente.post("/equipa", json={"nome": "Pikachu", "tipo": "Elétrico", "vida": 80, "ataque": 30})

    assert resposta.status_code == 422
    assert len(cliente.get("/equipa").json()) == 2
```

Corrido com o teste da captura antes dele, falha com `assert 3 == 2`. Sozinho, com o `::` e o nome do teste, passa. Os testes usam todos o mesmo treinador, e o Squirtle do teste anterior ainda lá está. Rever: [Cada teste começa do zero](../05-testes-com-pytest.md#cada-teste-começa-do-zero).

A solução é a de sempre, cada teste começar do zero, mas aqui com uma volta a mais. O treinador e o ginásio não estão no ficheiro de testes: estão dentro do `api.py`, criados uma vez, quando o módulo é importado. A solução é pôr a criação da aplicação numa função, que cria tudo de novo de cada vez que é chamada:

```python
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

    # As outras rotas, com o mesmo recuo.

    return app


# A aplicação que o uvicorn arranca: python -m uvicorn pokedex.api:app
app = criar_aplicacao()
```

As rotas passam a ser funções de dentro, como a de um decorador. Usam o `treinador` e o `ginasio` da chamada em que foram criadas, e lembram-se deles depois de o `criar_aplicacao` acabar. Duas chamadas fazem duas aplicações, cada uma com o seu treinador. A última linha cria a aplicação do uvicorn, que continua a arrancar com `pokedex.api:app`. Rever: [Um decorador com uma função de dentro](06-iteracao-e-geradores.md#um-decorador-com-uma-função-de-dentro).

No ficheiro de testes, uma fixture dá a cada teste um cliente ligado a uma aplicação nova:

```python
@pytest.fixture
def cliente():
    """Devolve um cliente de testes ligado a uma aplicação nova."""
    return TestClient(criar_aplicacao())
```

Cada teste recebe o `cliente` como parâmetro, e o teste do tipo errado passa, depois do da captura ou sozinho.

```mermaid
flowchart TB
    fixture["fixture cliente: TestClient(criar_aplicacao())"]
    fixture -- "1.ª chamada" --> t1["teste da captura: o seu Ash, que fica com o Squirtle"]
    fixture -- "2.ª chamada" --> t2["teste do tipo errado: outro Ash, só com dois Pokémon"]
```

Cada chamada da fixture cria uma aplicação com o seu treinador. O Squirtle do primeiro teste fica no Ash do primeiro teste, e o segundo nunca o vê.

### Testar a rota e testar a regra

O `testes/test_ginasio.py` já tem o teste da sétima captura, que confirma que o treinador lança `EquipaCheia`. O `testes/test_api.py` tem outro, que confirma que a API responde 409. Parecem o mesmo teste duas vezes, e não são.

O teste da regra confirma o domínio: o `capturar` recusa a sétima captura e deixa a equipa com seis. O teste da rota confirma a tradução: o pedido HTTP chega à regra, e a recusa volta como 409, com a mensagem do treinador. No `testes/test_api.py` da versão 08, o teste da rota é este:

```python
def test_a_setima_captura_responde_409(cliente):
    """Com seis Pokémon na equipa, a captura seguinte responde 409, com a mensagem do treinador."""
    for numero in range(4):
        cliente.post("/equipa", json={"nome": f"Vulpix {numero + 1}", "tipo": "Fogo", "vida": 60, "ataque": 20})

    resposta = cliente.post("/equipa", json={"nome": "Ponyta", "tipo": "Fogo", "vida": 60, "ataque": 20})

    assert resposta.status_code == 409
    assert "não pode capturar Ponyta" in resposta.json()["detail"]
```

A preparação faz-se pela própria API: o teste não chega ao treinador, que está dentro da aplicação, e por isso enche a equipa com quatro capturas. Cada teste apanha erros diferentes. Se alguém tirar o `try` da rota, ou trocar o 409 por outro código, só falha o da rota. O teste da regra guarda a regra, e o da rota guarda a tradução.

<details>
<summary>Para ires mais longe: o tamanho máximo a 7 e a 5</summary>

Se alguém mudar o tamanho máximo da equipa para 7, falham os dois testes, e também o do ficheiro com sete Pokémon: a sétima captura passa a ser aceite. Para 5, só falha o da regra. O teste da rota recebe o 409 na mesma, uma captura mais cedo, porque só confirma que a última captura é recusada. É o teste da regra que guarda o número exato.

</details>

## Parte 6: Parâmetros, dados e outras ferramentas

### Um parâmetro no caminho

Para ver só um Pokémon da equipa, uma rota por posição, `/equipa/1`, `/equipa/2`, e por aí fora, não servia. O número de rotas dependia do tamanho da equipa.

Um **parâmetro de caminho** é uma parte do caminho que muda de pedido para pedido, escrita entre chavetas no decorador, como `/equipa/{posicao}`. A função da rota tem um parâmetro com o mesmo nome, e a FastAPI entrega-lhe a parte do caminho que chegou. Com a anotação `int`, converte-a num inteiro, ou responde 422. Uma rota pode ter as duas coisas ao mesmo tempo: o parâmetro entre chavetas, que vem do caminho, e um modelo, que vem do corpo.

A versão 08 do ginásio não tem esta rota. Acrescentada dentro do `criar_aplicacao`, a seguir ao `ver_equipa`, seria assim:

```python
    @app.get("/equipa/{posicao}")
    def ver_pokemon(posicao: int) -> dict:
        """GET /equipa/{posicao}: devolve o Pokémon dessa posição da equipa, a contar de 1, ou 404."""
        if not 1 <= posicao <= len(treinador.equipa):
            raise HTTPException(status_code=404, detail=f"Não há Pokémon na posição {posicao}.")
        return pokemon_para_dicionario(treinador.equipa[posicao - 1])
```

A posição conta de 1, como no menu, e por isso a lista usa `posicao - 1`. Uma comparação encadeada diz se a posição existe. Rever: [Comparações encadeadas](02-python-idiomatico-e-contratos.md#comparações-encadeadas). Com a equipa inicial, os pedidos dão isto:

| Pedido | Código | Corpo |
| --- | --- | --- |
| `GET /equipa/1` | 200 | `{"nome":"Charmander","tipo":"Fogo","vida":90,"ataque":40}` |
| `GET /equipa/3` | 404 | `{"detail":"Não há Pokémon na posição 3."}` |
| `GET /equipa/0` | 404 | `{"detail":"Não há Pokémon na posição 0."}` |
| `GET /equipa/dois` | 422 | Um `detail` com `loc` igual a `["path","posicao"]` e um `msg` que começa por `Input should be a valid integer` |

O 404 é o "não há nada neste caminho" da tabela da parte 1: o pedido pede uma coisa que não existe. O 422 do `dois` vem da anotação, antes de a função correr, como no corpo, e o `loc` diz que o problema está no caminho, `path`.

A ordem das rotas conta. A FastAPI experimenta-as pela ordem em que estão escritas e fica com a primeira que serve. Uma rota `GET /equipa/total`, escrita depois do `GET /equipa/{posicao}`, nunca corria. O pedido entrava na primeira, com `total` no lugar da posição, e a resposta era 422. A rota com o caminho fixo escreve-se antes da que tem o parâmetro.

<details>
<summary>Para ires mais longe: parâmetros na query</summary>

Um endereço pode acabar num ponto de interrogação seguido de pares `nome=valor`, como `/combates?vencedor=Ash`. Essa parte chama-se query, "pergunta", e serve para opções, como um filtro. Na FastAPI, um parâmetro da função que não está no caminho nem é um modelo vem da query. Com um valor por omissão, fica opcional:

```python
    @app.get("/combates")
    def historico(vencedor: Optional[str] = None) -> list[dict]:
        """GET /combates: devolve o histórico; com ?vencedor=..., só os combates desse vencedor."""
        combates = [asdict(combate) for combate in ginasio.combates]
        if vencedor is None:
            return combates
        return [combate for combate in combates if combate["vencedor"] == vencedor]
```

Depois de três `POST /combates` numa aplicação nova, `/combates?vencedor=Misty` devolve só o primeiro, e `/combates?vencedor=Brock` devolve a lista vazia, com 200. O `Optional` importa-se do `typing`.

</details>

### Os dados vivem em memória

O treinador e o ginásio da API são objetos em memória: existem enquanto o processo do servidor existir. Depois de um reinício do servidor, à mão ou pelo `--reload`, a equipa volta a ter só o Charmander e o Bulbasaur, sem histórico. Uma API a sério guarda os dados fora do processo, para sobreviverem a um reinício e serem os mesmos para todos os clientes. Pode guardá-los num ficheiro JSON, com o `guardar_treinador` e o `carregar_treinador` do pacote, ou, quando os dados crescem, numa base de dados, como o PostgreSQL dos temas de SQL. A rota não escreve no ficheiro nem na base de dados por si: chama uma função que o faz, como chama o `capturar`.

### O Flask e o Django vieram antes

A FastAPI não foi a primeira forma de fazer servidores web em Python. Quando se procura ajuda na internet, aparecem muitas vezes dois nomes mais antigos:

| Ferramenta | Ano | Tamanho | Uma rota escreve-se com |
| --- | --- | --- | --- |
| Django | 2005 | Grande, com as páginas, a base de dados, um painel de administração e as contas dos utilizadores | Uma função ou uma classe, ligada ao caminho num ficheiro próprio |
| Flask | 2010 | Pequeno, e o resto, como a validação, junta-se com outras bibliotecas | Uma função com um decorador |
| FastAPI | 2018 | Pequeno, com a validação do Pydantic e a descrição em OpenAPI | Uma função com um decorador e anotações de tipo |

Os três fazem servidores HTTP, e o que se aprende aqui, como as rotas, os métodos, os códigos de estado e o JSON, serve nos três.

## Exemplo guiado: o primeiro da equipa, do contrato ao teste

### O problema

Num combate, o Ash luta com o primeiro Pokémon da equipa que tenha vida. Na equipa inicial, é o Charmander, e a Misty só tem Pokémon de água: o Ash perde o primeiro combate. Com o Bulbasaur à frente, ganhava-o. Um cliente da API tem de poder escolher quem fica em primeiro.

O exemplo usa quase tudo o que este guia mostrou: um parâmetro no caminho, uma regra nova no domínio, um 404, um 409 e os testes das duas camadas. A versão 08 não o tem. Para o experimentares, faz os passos numa cópia da pasta [08-api-com-fastapi](../../exemplos/python-avancado/pokemon/08-api-com-fastapi/), com um ambiente como o de [Preparar o projeto](08-api-com-fastapi-laboratorio.md#preparar-o-projeto), no laboratório.

### O contrato

Antes do código, a rota:

| Rota | O que recebe | Quando corre bem | Quando recusa |
| --- | --- | --- | --- |
| `POST /equipa/{posicao}/frente` | A posição, no caminho, a contar de 1 | 200, com a equipa na ordem nova | 404, sem nenhum Pokémon nessa posição; 409, se esse Pokémon estiver KO |

É um `POST`, porque muda a equipa, e responde 200, porque não guarda nada novo. As duas recusas são diferentes. Uma posição 5, numa equipa de dois, pede uma coisa que não existe: 404. Um Pokémon KO existe, mas não pode lutar naquele momento, e a mesma posição era aceite depois de uma cura: 409.

### Onde fica cada recusa

A segunda recusa é uma regra do jogo: o menu e a janela também a teriam de cumprir. Fica no domínio, numa exceção nova, no fim do `pokedex/erros.py`, e num método do `Treinador`, no `pokedex/ginasio.py`:

```python
class PokemonSemVida(ErroDoGinasio):
    """Um Pokémon KO não pode ser o primeiro da equipa."""
```

```python
    def por_a_frente(self, posicao: int) -> None:
        """Passa o Pokémon dessa posição, a contar de 1, para o início da equipa.

        Quem chama garante que a posição existe. Um Pokémon KO não passa para a
        frente: lança PokemonSemVida, e a equipa fica como estava.
        """
        pokemon = self.equipa[posicao - 1]
        if pokemon.vida == 0:
            raise PokemonSemVida(f"{pokemon.nome} está KO e não pode ser o primeiro.")
        self.equipa.remove(pokemon)
        self.equipa.insert(0, pokemon)
```

O `remove` tira o Pokémon da lista, e o `insert(0, ...)` põe-no no início. A recusa vem antes da mudança, como em todas as regras do jogo. O import dos erros, no `ginasio.py`, ganha a `PokemonSemVida`.

A primeira recusa é do pedido: a posição é a forma de o cliente dizer de que Pokémon fala. Fica na rota.

### A rota

No `pokedex/api.py`, o import dos erros ganha também a `PokemonSemVida`. Dentro do `criar_aplicacao`, a seguir às rotas da equipa:

```python
    @app.post("/equipa/{posicao}/frente")
    def por_a_frente(posicao: int) -> list[dict]:
        """POST /equipa/{posicao}/frente: esse Pokémon passa a ser o primeiro da equipa, ou 404, ou 409."""
        if not 1 <= posicao <= len(treinador.equipa):
            raise HTTPException(status_code=404, detail=f"Não há Pokémon na posição {posicao}.")
        try:
            treinador.por_a_frente(posicao)
        except PokemonSemVida as erro:
            raise HTTPException(status_code=409, detail=str(erro))
        return ver_equipa()
```

Lê-se pela ordem das recusas: primeiro o 404, depois a chamada ao domínio, dentro do `try`, e só no fim a resposta. A função de uma rota continua a ser uma função: por isso, esta pode chamar o `ver_equipa`, para devolver a equipa na ordem nova.

### O que muda no combate

Duas APIs acabadas de arrancar, e os mesmos pedidos `POST /combates`. Na segunda, faz-se antes um `POST /equipa/2/frente`. A Misty escolhe sempre o que tem mais vida:

| Combate | Com o Charmander à frente | Com o Bulbasaur à frente |
| --- | --- | --- |
| 1.º | Charmander (90) contra Starmie (120): 201, vence a Misty | Bulbasaur (110) contra Starmie (120): 201, vence o Ash |
| 2.º | Bulbasaur (110) contra Staryu (80): 201, vence o Ash | Bulbasaur (40) contra Staryu (80): 201, vence o Ash |
| 3.º | Bulbasaur (85) contra Starmie (40): 201, vence o Ash | A Misty não tem Pokémon com vida: 409 |
| 4.º | A Misty não tem Pokémon com vida: 409 | 409 outra vez |

Na segunda API, o Charmander nem chega a lutar. Na primeira, fica KO logo no primeiro combate. A partir daí, um `POST /equipa/1/frente` responde 409, com `Charmander está KO e não pode ser o primeiro.`

### Os testes

O teste da regra fica no `testes/test_ginasio.py`, com a `PokemonSemVida` no import dos erros. O Bulbasaur nasce KO, com 0 de vida:

```python
def test_um_pokemon_ko_nao_fica_em_primeiro():
    """A recusa vem antes da mudança: a equipa fica pela mesma ordem."""
    ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 0, 25, 20)])

    with pytest.raises(PokemonSemVida):
        ash.por_a_frente(2)

    assert [pokemon.nome for pokemon in ash] == ["Charmander", "Bulbasaur"]
```

Os da rota ficam no `testes/test_api.py`:

```python
def test_o_escolhido_passa_a_ser_o_primeiro_e_luta(cliente):
    """POST /equipa/2/frente põe o Bulbasaur à frente, e é ele que luta."""
    resposta = cliente.post("/equipa/2/frente")

    assert resposta.status_code == 200
    assert [pokemon["nome"] for pokemon in resposta.json()] == ["Bulbasaur", "Charmander"]
    assert cliente.post("/combates").json()["pokemon_desafiante"] == "Bulbasaur"


def test_uma_posicao_sem_pokemon_responde_404(cliente):
    """A equipa tem dois: a posição 3 não existe."""
    assert cliente.post("/equipa/3/frente").status_code == 404


def test_um_pokemon_ko_nao_passa_para_a_frente(cliente):
    """Depois do primeiro combate, o Charmander está KO: 409, com a mensagem do treinador."""
    cliente.post("/combates")

    resposta = cliente.post("/equipa/1/frente")

    assert resposta.status_code == 409
    assert "Charmander está KO" in resposta.json()["detail"]
```

O 409 prepara-se pela própria API, com um combate. Com os 38 testes da versão 08 e estes quatro, o `python -m pytest` diz `42 passed`. O menu e a janela não mudaram, e podem usar o método novo quando quiserem.

## Erros frequentes

### `{"detail":"Not Found"}`

O caminho não corresponde a nenhuma rota: uma letra a mais, como `/equipas`, ou uma rota que ainda não escreveste. O endereço `http://127.0.0.1:8000/`, sem caminho, também dá 404, porque a API não tem a rota `/`. Confirma o caminho na página `/docs`, que mostra todas as rotas.

### `{"detail":"Method Not Allowed"}`

O caminho existe, mas não com esse método. Acontece quase sempre ao abrir uma rota `POST` na barra de endereços, como `http://127.0.0.1:8000/equipa/curar`: o browser só faz pedidos `GET`. Faz o pedido na página `/docs`, com o `Try it out`.

### Um 422 com `json_invalid`

No `Try it out`, o texto do corpo não é JSON válido, e o `msg` diz `JSON decode error`. Acontece ao colar um corpo novo sem apagar o que lá estava, ou com uma vírgula a mais no fim. Apaga tudo na caixa do corpo e escreve um só objeto, entre chavetas.

## Palavras novas deste guia

- API: uma interface feita para outros programas, que recebem respostas com dados em vez de linhas para ler.
- Serviço web: um programa que atende pedidos e responde pela rede, como na web; em inglês, webservice.
- Cliente: o programa que envia um pedido e espera pela resposta, como o browser.
- Servidor: o programa que fica à espera de pedidos e responde a cada um.
- Pedido HTTP: a mensagem do cliente, com o método, o caminho e, às vezes, um corpo.
- Método: a palavra que diz o tipo de pedido, como `GET`, para ler, ou `POST`, para enviar dados ou pedir uma ação.
- Resposta HTTP: a mensagem do servidor, com o código de estado e, quase sempre, um corpo.
- Código de estado: o número de três algarismos que resume o que aconteceu ao pedido, como 200, 404 ou 409.
- Corpo: a parte de um pedido ou de uma resposta que leva os dados, aqui em JSON.
- Cabeçalho: uma linha de informação sobre o pedido ou a resposta, como o tipo do corpo.
- Rota: a combinação de um método e de um caminho a que o servidor responde, como `POST /equipa`.
- Contrato: a lista das rotas, com o que cada uma recebe, o que responde quando corre bem e como recusa.
- FastAPI: a biblioteca de Python que liga cada rota a uma função e escreve as respostas em JSON.
- Uvicorn: o servidor que escuta os pedidos numa porta e os entrega à aplicação da FastAPI.
- Porta: o número que distingue os servidores que correm no mesmo computador, como a 8000.
- OpenAPI: a forma comum de descrever uma API em JSON, que a FastAPI escreve em `/openapi.json` e mostra em `/docs`.
- Pydantic: a biblioteca que lê as anotações de uma classe e verifica os dados quando o programa corre.
- Modelo: uma classe do Pydantic, filha de `BaseModel`, com um campo anotado por dado.
- `HTTPException`: a exceção da FastAPI que vira uma resposta com o código e a mensagem que leva.
- `TestClient`: o cliente da FastAPI que faz pedidos à aplicação em memória, sem servidor, nos testes.
- Parâmetro de caminho: uma parte do caminho que muda de pedido para pedido, escrita entre chavetas na rota.

## O que vem a seguir

Uma API a sério guarda os dados numa base de dados. Na [Integração com o Python](../../02-sql-fundamentos/05-integracao-com-o-python.md), dos temas de SQL, um programa em Python lê e muda uma base de dados PostgreSQL. Uma rota pode chamar essas funções, como aqui chama o `capturar`.

## Para saber mais

- [FastAPI, First Steps](https://fastapi.tiangolo.com/tutorial/first-steps/): a primeira aplicação, o uvicorn e a página `/docs`, no tutorial oficial da FastAPI, em inglês.
- [Request Body](https://fastapi.tiangolo.com/tutorial/body/): os modelos do Pydantic no corpo de um pedido, em inglês.
- [Handling Errors](https://fastapi.tiangolo.com/tutorial/handling-errors/): a `HTTPException` e os códigos de estado, em inglês.
- [Testing](https://fastapi.tiangolo.com/tutorial/testing/): o `TestClient` com o pytest, em inglês.
- [HTTP response status codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status): a lista dos códigos de estado, com o que cada um quer dizer, na MDN, em inglês.

![Rodapé](../../imagens/rodape.png)
