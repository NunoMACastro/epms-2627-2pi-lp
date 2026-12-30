![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Web e API Python com FastAPI

Praticas, no cartão de transportes, uma API pequena para a bilheteira, com testes que correm sem servidor. Os exercícios 1 a 8 são obrigatórios e fazem-se pela ordem. Trabalhas numa pasta nova, `cartao-com-api`, fora da pasta do repositório dos alunos, e as respostas por palavras ficam no `respostas.md`. Para rever: o [guia do tema](08-api-com-fastapi.md) e o [laboratório](08-api-com-fastapi-laboratorio.md).

## O cenário

O cartão é o pacote `cartoes` da [ficha do tema 07](07-pacotes-e-serializacao-exercicios.md), com o código do cartão no `cartoes/cartao.py`. É o `Cartao(numero)`, com as viagens que ainda tem, o `carregar(viagens)` e o `validar()`, as recusas filhas da `ErroDoCartao` e o limite de 50 viagens. Cria a pasta `cartao-com-api` e copia lá para dentro três coisas da `cartao-em-pacote`: a pasta `cartoes`, a pasta `testes` e o `pyproject.toml`, se já o tens. A `.venv` não se copia. Se ainda não tens o pacote, faz primeiro o exercício 1 da ficha do tema 07, o cartão num pacote.

Na pasta nova, cria e ativa um ambiente virtual e instala as bibliotecas da API, como nos passos 3 e 4 de [Preparar o projeto](08-api-com-fastapi-laboratorio.md#preparar-o-projeto), no laboratório. No fim do `pyproject.toml`, ou num ficheiro novo com esse nome, se ainda não o tens, acrescenta esta secção. Como no laboratório, esconde os avisos das bibliotecas, que não vêm do teu código:

```toml
[tool.pytest.ini_options]
filterwarnings = ["ignore::DeprecationWarning:fastapi.*", "ignore::DeprecationWarning:starlette.*"]
```

Antes de mudares mais alguma coisa, `python -m pytest` tem de passar sem falhas.

Queremos uma API para a bilheteira tratar dos cartões, que um programa de fora, como uma aplicação de telemóvel, possa usar. A API guarda em memória três cartões: o 1111, com 2 viagens, o 2222, com 10, e o 3333, com 0. Cada cartão aparece em JSON com o número e as viagens, como `{"numero": 2222, "viagens": 10}`.

O contrato da API é este:

| Rota | O que recebe | Quando corre bem | Quando recusa |
| --- | --- | --- | --- |
| `GET /limite` | Nada | 200, com `{"viagens_maximas": 50}` | Não recusa |
| `GET /cartoes` | Nada | 200, com a lista dos cartões, pela ordem em que foram criados | Não recusa |
| `GET /cartoes/{numero}` | O número, no caminho | 200, com o cartão | 404, sem nenhum cartão com esse número; 422, se o número não for um inteiro |
| `POST /cartoes/{numero}/carregar` | O número, no caminho, e `{"viagens": 5}`, no corpo | 200, com o cartão carregado | 404 e 422, como acima; 422 também, se as viagens não forem um inteiro de 1 a 50; 409, se o cartão recusar |
| `POST /cartoes/{numero}/validar` | O número, no caminho | 200, com o cartão, com menos uma viagem | 404 e 422, como acima; 409, se o cartão recusar |
| `POST /cartoes` | `{"numero": 4321}`, no corpo | 201, com o cartão novo, sem viagens | 422, se o número não for um inteiro de 1000 a 9999; 409, se já houver um cartão com esse número |

A API recusa sem mudar nada. O `detail` de um 409 do cartão é a mensagem da exceção dele. O de um 404, para o número 9999, é `Não há nenhum cartão com o número 9999.` As regras do cartão ficam no `Cartao`: a API procura o cartão, chama o método e traduz a recusa.

## O contrato

### Exercício 1: Ler o contrato

Sem escrever código, prevê o código de estado de cada um destes pedidos, feitos por esta ordem a uma API acabada de arrancar. Para os que respondem 200, prevê também com quantas viagens fica o cartão. Escreve no `respostas.md` uma linha por pedido, com o código e a razão, numa frase curta.

1. `GET /cartoes/2222`
2. `POST /cartoes/2222/carregar`, com o corpo `{"viagens": 45}`
3. `POST /cartoes/2222/carregar`, com o corpo `{"viagens": "cinco"}`
4. `POST /cartoes/3333/validar`
5. `GET /cartoes/9999`
6. `POST /cartoes/1111/validar`
7. `GET /cartoes/1111/validar`
8. `POST /cartoes`, com o corpo `{"numero": 1111}`

Rever: [A resposta traz um código de estado](08-api-com-fastapi.md#a-resposta-traz-um-código-de-estado) e [Uma recusa do jogo passa a 409](08-api-com-fastapi.md#uma-recusa-do-jogo-passa-a-409).

<details>
<summary>Pista</summary>

Para cada pedido, pergunta: existe esta rota, com este método? O corpo cumpre o contrato? E o pedido cabe nos cartões, como eles estão naquele momento?

</details>

## As primeiras rotas

### Exercício 2: A primeira rota

No ficheiro `cartoes/api.py`, cria a aplicação da FastAPI, com o nome `app`, e uma só rota, a `GET /limite`. O 50 é uma regra do cartão: vem do `cartoes/cartao.py`, e não se escreve outra vez na API. Se o teu cartão não tem uma constante com esse valor, cria-a lá primeiro. Para confirmares, muda-a para 60 com o servidor a correr: a resposta da rota tem de mudar com ela. Repõe o 50.

Arranca o servidor com `python -m uvicorn cartoes.api:app --reload`, e vê a rota no browser. Depois, escreve os testes num ficheiro novo, `testes/test_api.py`, com um cliente criado uma vez, no início do ficheiro:

- `GET /limite` responde 200, com `{"viagens_maximas": 50}`;
- `GET /limites`, que não existe, responde 404.

Rever: [A FastAPI liga um caminho a uma função](08-api-com-fastapi.md#a-fastapi-liga-um-caminho-a-uma-função), [O uvicorn põe a aplicação a escutar](08-api-com-fastapi.md#o-uvicorn-põe-a-aplicação-a-escutar) e [O TestClient faz pedidos sem servidor](08-api-com-fastapi.md#o-testclient-faz-pedidos-sem-servidor).

<details>
<summary>Pista</summary>

A função da rota devolve um dicionário, e a FastAPI escreve-o em JSON. Os testes não precisam do servidor: importam o `app`.

</details>

### Exercício 3: Uma bilheteira nova para cada teste

**a)** A aplicação e a rota passam para dentro de uma função, `criar_aplicacao()`. O fim do ficheiro fica com `app = criar_aplicacao()`, para o uvicorn. Nos testes, uma fixture dá a cada um um cliente ligado a uma aplicação nova. Os dois testes do exercício 2 continuam a passar, agora com o cliente da fixture, e o servidor continua a arrancar com o mesmo comando.

**b)** A função cria também os três cartões do cenário, e a API ganha a rota `GET /cartoes`. O caso novo:

- `GET /cartoes` responde 200, com `[{"numero": 1111, "viagens": 2}, {"numero": 2222, "viagens": 10}, {"numero": 3333, "viagens": 0}]`.

Rever: [Uma aplicação nova para cada teste](08-api-com-fastapi.md#uma-aplicação-nova-para-cada-teste).

<details>
<summary>Pista</summary>

Um cartão novo começa com 0 viagens, e só ganha viagens pelo `carregar`. Que chamadas fazes para cada um dos três, e porque é que uma delas não pode acontecer?

</details>

### Exercício 4: Um cartão pelo número

Acrescenta a rota `GET /cartoes/{numero}`. Os casos:

- `GET /cartoes/3333` responde 200, com `{"numero": 3333, "viagens": 0}`;
- `GET /cartoes/9999` responde 404, e o `detail` é `Não há nenhum cartão com o número 9999.`;
- `GET /cartoes/abc` responde 422.

Rever: [Um parâmetro no caminho](08-api-com-fastapi.md#um-parâmetro-no-caminho) e [Uma recusa do jogo passa a 409](08-api-com-fastapi.md#uma-recusa-do-jogo-passa-a-409).

<details>
<summary>Pista</summary>

Procurar um cartão pelo número vai fazer falta noutras rotas, e o 404 também. Onde escreves essa procura uma só vez?

</details>

## Mudar os cartões

### Exercício 5: Carregar com validação

**a)** Acrescenta a rota `POST /cartoes/{numero}/carregar`. O corpo verifica-se com um modelo do Pydantic, a classe `Carregamento`. Os casos:

- carregar 5 viagens no 2222 responde 200, com `{"numero": 2222, "viagens": 15}`;
- carregar 1 viagem no 1111 responde 200, com 3 viagens, e carregar 50 no 3333 também, com 50;
- carregar 0 viagens no 2222 responde 422, e o 2222 continua com 10;
- carregar 51 viagens no 3333 responde 422;
- carregar 5 viagens no 9999 responde 404, com o mesmo `detail` do exercício 4.

**b)** A recusa do próprio cartão passa a ser uma resposta. O caso:

- carregar 45 viagens no 2222 responde 409, o `detail` é `Só cabem mais 40 viagens; pediste 45.`, e o 2222 continua com 10.

Rever: [Um parâmetro no caminho](08-api-com-fastapi.md#um-parâmetro-no-caminho), [Um modelo do Pydantic descreve o corpo](08-api-com-fastapi.md#um-modelo-do-pydantic-descreve-o-corpo), [Literal e Field: as regras de cada campo](08-api-com-fastapi.md#literal-e-field-as-regras-de-cada-campo) e [Uma recusa do jogo passa a 409](08-api-com-fastapi.md#uma-recusa-do-jogo-passa-a-409).

<details>
<summary>Pista</summary>

O 51 e o 45 são os dois recusados pelo `Cartao`, mas com códigos diferentes no contrato. Qual deles podia ser aceite noutro cartão, ou noutro momento?

</details>

### Exercício 6: Validar uma viagem

**a)** Acrescenta a rota `POST /cartoes/{numero}/validar`. Os casos:

- validar o 1111 responde 200, com `{"numero": 1111, "viagens": 1}`;
- depois de duas validações no 1111, a terceira responde 409, com a mensagem do teu cartão no `detail`, como `O cartão 1111 não tem viagens.`, e o 1111 fica com 0;
- validar o 9999 responde 404, com o mesmo `detail` do exercício 4.

**b)** Tira, de propósito, o `try` da rota, e deixa só a chamada ao `validar`. Corre todos os testes do projeto. No `respostas.md`, diz que teste falhou e porque é que os testes do `test_cartao.py` continuam a passar. Repõe o `try`.

Rever: [Uma recusa do jogo passa a 409](08-api-com-fastapi.md#uma-recusa-do-jogo-passa-a-409) e [Testar a rota e testar a regra](08-api-com-fastapi.md#testar-a-rota-e-testar-a-regra).

<details>
<summary>Pista</summary>

O teste só fala com a API: não chega ao cartão, que está dentro da aplicação. Como deixas o 1111 sem viagens, só com pedidos?

</details>

### Exercício 7: Um cartão novo

Acrescenta a rota `POST /cartoes`, que cria um cartão sem viagens. Os casos:

- criar o 4321 responde 201, com `{"numero": 4321, "viagens": 0}`, e o `GET /cartoes/4321` passa a responder 200;
- criar o 1111 responde 409, com o `detail` `O cartão 1111 já existe.`, o 1111 continua com 2 viagens, e a bilheteira com três cartões;
- criar o 1000 e criar o 9999 responde 201;
- criar o 999 e criar o 10000 responde 422, e a bilheteira continua com três cartões.

Rever: [Um modelo do Pydantic descreve o corpo](08-api-com-fastapi.md#um-modelo-do-pydantic-descreve-o-corpo), [201 quando fica uma coisa nova](08-api-com-fastapi.md#201-quando-fica-uma-coisa-nova) e [Uma recusa do jogo passa a 409](08-api-com-fastapi.md#uma-recusa-do-jogo-passa-a-409).

<details>
<summary>Pista</summary>

O corpo é outro, e pede outro modelo. O número repetido não é um erro do corpo: de que depende?

</details>

## A API de um colega

### Exercício 8: O teste que depende do vizinho

Um colega fez uma API à parte, para os avisos do dia da bilheteira. Guarda-a no `avisos.py`, na pasta do projeto, ao lado da `cartoes`:

```python
"""avisos.py: uma API com os avisos do dia da bilheteira."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

avisos = []


class AvisoNovo(BaseModel):
    """O corpo de um aviso: um texto que não está vazio."""

    texto: str = Field(min_length=1)


def criar_aplicacao() -> FastAPI:
    """Cria a aplicação dos avisos."""
    app = FastAPI(title="Avisos da bilheteira")

    @app.get("/avisos")
    def ver_avisos() -> list[str]:
        """GET /avisos: devolve os avisos, pela ordem em que chegaram."""
        return avisos

    @app.post("/avisos", status_code=201)
    def juntar_aviso(novo: AvisoNovo) -> list[str]:
        """POST /avisos: junta um aviso no fim e devolve a lista."""
        avisos.append(novo.texto)
        return avisos

    return app


app = criar_aplicacao()
```

E guarda os testes dela no `testes/test_avisos.py`:

```python
"""test_avisos.py: os testes da API dos avisos."""

import pytest
from fastapi.testclient import TestClient

from avisos import criar_aplicacao


@pytest.fixture
def cliente():
    """Devolve um cliente de testes ligado a uma aplicação nova."""
    return TestClient(criar_aplicacao())


def test_juntar_um_aviso(cliente):
    """POST /avisos responde 201, com a lista que passa a ter o aviso."""
    resposta = cliente.post("/avisos", json={"texto": "A máquina 2 não tem troco."})

    assert resposta.status_code == 201
    assert resposta.json() == ["A máquina 2 não tem troco."]


def test_o_dia_comeca_sem_avisos(cliente):
    """GET /avisos, numa aplicação nova, responde com a lista vazia."""
    assert cliente.get("/avisos").json() == []


def test_um_aviso_sem_texto_responde_422(cliente):
    """O modelo recusa o texto vazio, e a lista fica como estava."""
    assert cliente.post("/avisos", json={"texto": ""}).status_code == 422
    assert cliente.get("/avisos").json() == []
```

Os testes usam uma fixture e o `criar_aplicacao`, como os teus. Mesmo assim, com `python -m pytest testes/test_avisos.py`, dois dos três falham. Se correres cada um sozinho, passam todos. Encontra a causa no `avisos.py` e corrige-a, sem mudares os testes. Duas aplicações abertas ao mesmo tempo também não podem partilhar avisos.

No fim do `avisos.py`, escreve o relatório do erro em três linhas de comentário: `# Caso:`, com o que um teste esperava e o que recebeu, `# Causa:` e `# Mudei:`.

Rever: [Uma aplicação nova para cada teste](08-api-com-fastapi.md#uma-aplicação-nova-para-cada-teste).

<details>
<summary>Pista</summary>

O teste que falha recebeu um aviso que não juntou. Que teste o juntou, e onde ficou guardado, depois de esse teste acabar?

</details>

## Desafios

### Desafio 1: O contrato num teste

Escreve um teste que faz os oito pedidos do exercício 1, pela mesma ordem. Guarda os códigos numa lista e confirma-os de uma vez, com as tuas previsões corrigidas. No fim, confirma também as viagens dos três cartões. Escreve um segundo teste para um nono pedido, `POST /cartoes/9999/carregar` com o corpo `{"viagens": 0}`: o cartão não existe, e o corpo está errado. Prevê qual dos dois códigos ganha antes de o correres.

Rever: [Uma recusa do jogo passa a 409](08-api-com-fastapi.md#uma-recusa-do-jogo-passa-a-409).

<details>
<summary>Pista</summary>

Para o nono pedido, segue o diagrama do percurso de um pedido: quem o vê primeiro, o modelo ou a função da rota?

</details>

### Desafio 2: Os cartões com viagens que cheguem

A rota `GET /cartoes` passa a aceitar uma opção no endereço. `GET /cartoes?minimo=5` responde só com os cartões que têm, pelo menos, 5 viagens. Sem a opção, continua a responder com todos. Os casos:

- com `minimo=5`, só o 2222; com `minimo=2`, o 1111 e o 2222;
- com `minimo=11`, a lista vazia, com 200;
- sem a opção, os três, e o teste do exercício 3 continua a passar.

Rever: o bloco "Para ires mais longe: parâmetros na query", no fim de [Um parâmetro no caminho](08-api-com-fastapi.md#um-parâmetro-no-caminho).

<details>
<summary>Pista</summary>

Um parâmetro da função que não está no caminho nem é um modelo vem da query. Que valor por omissão faz a rota responder com os três?

</details>

### Desafio 3: Os cartões do ficheiro

Este desafio é para quem fez os exercícios 2 a 4 da ficha do tema 07, com o `guardar_cartoes` e o `carregar_cartoes`. A API passa a usar um ficheiro, o `cartoes.json`. Ao arrancar, carrega os cartões dele, se existir; senão, começa com os três. Tem também uma rota `POST /cartoes/guardar`, que grava os cartões nele e responde 200 com a lista.

Os testes não podem depender do `cartoes.json` da pasta do projeto. Escreve um em que uma aplicação carrega 5 viagens no 2222 e guarda, e outra, com o mesmo ficheiro, mostra o 2222 com 15. Se fizeste o menu da bilheteira, confirma com as duas interfaces: guarda na página `/docs`, para o servidor e abre o menu.

Rever: [Os dados vivem em memória](08-api-com-fastapi.md#os-dados-vivem-em-memória).

<details>
<summary>Pista</summary>

O `criar_aplicacao` pode receber o caminho do ficheiro como parâmetro. A fixture `tmp_path` dá a cada teste uma pasta nova e vazia.

</details>

## Critérios de conclusão

- O pacote `cartoes` tem o `api.py`, com as seis rotas do contrato, e a pasta `testes` tem o `test_api.py`.
- Com o ambiente ativo, `python -m pytest` passa sem falhas, com os casos dos exercícios 2 a 7 e os três testes do 8.
- Cada teste recebe uma aplicação nova da fixture, e os testes passam juntos e sozinhos.
- O `api.py` não repete nenhuma regra do cartão: o 50 vem do `cartao.py`, e as recusas de 409 do carregar e do validar vêm das exceções. As viagens só mudam pelos métodos do cartão.
- O `respostas.md` tem os oito códigos do exercício 1, com a razão de cada um, e a resposta do 6 b).
- O `avisos.py` acaba com o relatório do exercício 8, em três linhas.

![Rodapé](../../imagens/rodape.png)
