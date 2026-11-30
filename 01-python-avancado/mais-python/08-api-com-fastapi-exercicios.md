![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Web e API Python com FastAPI

Praticas, no pacote do cartão de transportes, uma API pequena para a bilheteira, com testes do `TestClient`: ler o contrato, ver os cartões, procurar um pelo número e carregar. Os exercícios 1 a 4 são obrigatórios. Guardas tudo numa pasta nova, `cartao-com-api`, fora da pasta do repositório dos alunos, e entregas essa pasta sem a `.venv`, como o professor indicar. Para rever: o [guia do tema](08-api-com-fastapi.md) e o [laboratório](08-api-com-fastapi-laboratorio.md).

## O cenário

O cartão é o pacote `cartoes` da [ficha do tema 07](07-pacotes-e-serializacao-exercicios.md), com o código do cartão no `cartoes/cartao.py`. É o `Cartao(numero)`, com as viagens que ainda tem, o `carregar(viagens)` e o `validar()`, as recusas filhas da `ErroDoCartao` e o limite de 50 viagens. Copia a pasta `cartao-em-pacote` para uma pasta nova, `cartao-com-api`, sem a `.venv`. Se ainda não tens o pacote, faz primeiro o exercício 1 da ficha do tema 07, o cartão num pacote.

Na pasta nova, cria e ativa um ambiente virtual e instala as bibliotecas da API, como nos passos 3 a 5 de [Preparar o projeto](08-api-com-fastapi-laboratorio.md#preparar-o-projeto), no laboratório. Antes de mudares alguma coisa, `python -m pytest` tem de passar sem falhas. Se aparecer no fim dos testes o aviso da anyio, `The anyio.abc.BlockingPortal alias is deprecated`, não vem do teu código: esconde-o como no passo 3 da fase 5 do laboratório.

Queremos uma API para a bilheteira tratar dos cartões, que um programa de fora, como uma aplicação de telemóvel, possa usar. A API guarda em memória os três cartões da ficha do tema 07: o 1111, com 2 viagens, o 2222, com 10, e o 3333, com 0. Cada cartão aparece em JSON com o número e as viagens, como `{"numero": 2222, "viagens": 10}`.

O contrato da API é este:

| Rota | O que recebe | Quando corre bem | Quando recusa |
| --- | --- | --- | --- |
| `GET /cartoes` | Nada | 200, com a lista dos três cartões, pela ordem dos números | Não recusa |
| `GET /cartoes/{numero}` | O número, no caminho | 200, com o cartão | 404, sem nenhum cartão com esse número |
| `POST /cartoes/{numero}/carregar` | O número, no caminho, e `{"viagens": 5}`, no corpo | 200, com o cartão carregado | 404, como acima; 422, se as viagens não forem um inteiro de 1 a 50; 409, se o cartão recusar |
| `POST /cartoes/{numero}/validar` | O número, no caminho | 200, com o cartão, com menos uma viagem | 404, como acima; 409, se o cartão recusar |

A API recusa sem mudar nada. O `detail` de um 409 é a mensagem da exceção do cartão. O de um 404, para o número 9999, é `Não há nenhum cartão com o número 9999.`, como no menu da ficha do tema 07. As regras do cartão ficam no `Cartao`: a API procura o cartão, chama o método e traduz a recusa.

## Exercício 1: Ler o contrato

Sem escrever código, prevê o código de estado de cada um destes pedidos, feitos por esta ordem a uma API acabada de arrancar. Para os que respondem 200, prevê também com quantas viagens fica o cartão. Escreve as respostas num ficheiro `respostas.txt`, na pasta, com uma linha por pedido e a razão, numa frase curta.

1. `GET /cartoes/2222`
2. `POST /cartoes/2222/carregar`, com o corpo `{"viagens": 45}`
3. `POST /cartoes/2222/carregar`, com o corpo `{"viagens": "cinco"}`
4. `POST /cartoes/3333/validar`
5. `GET /cartoes/9999`
6. `POST /cartoes/1111/validar`
7. `GET /cartoes/1111/validar`

Rever: [A resposta traz um código de estado](08-api-com-fastapi.md#a-resposta-traz-um-código-de-estado) e [Uma recusa do jogo passa a 409](08-api-com-fastapi.md#uma-recusa-do-jogo-passa-a-409).

<details>
<summary>Pista</summary>

Para cada pedido, pergunta: existe esta rota, com este método? O corpo cumpre o contrato? E o pedido cabe no cartão, como ele está naquele momento?

</details>

## Exercício 2: Ver os cartões

No ficheiro `cartoes/api.py`, escreve a API com a FastAPI e a primeira rota, `GET /cartoes`. A aplicação cria-se numa função `criar_aplicacao()`, que cria também os três cartões, e o fim do ficheiro tem `app = criar_aplicacao()`, para o uvicorn. Escreve os testes num ficheiro novo, `testes/test_api.py`, com uma fixture que dá a cada teste um cliente ligado a uma aplicação nova:

- `GET /cartoes` responde 200 com `[{"numero": 1111, "viagens": 2}, {"numero": 2222, "viagens": 10}, {"numero": 3333, "viagens": 0}]`.

Com o ambiente ativo, `python -m uvicorn cartoes.api:app --reload` arranca o servidor, e a página `/docs` mostra a rota.

Rever: [A FastAPI liga um caminho a uma função](08-api-com-fastapi.md#a-fastapi-liga-um-caminho-a-uma-função) e [Uma aplicação nova para cada teste](08-api-com-fastapi.md#uma-aplicação-nova-para-cada-teste).

<details>
<summary>Pista</summary>

Um cartão novo começa com 0 viagens, e o cartão só ganha viagens pelo `carregar`. Que chamadas fazes para cada um dos três, e porque é que uma delas não pode acontecer?

</details>

## Exercício 3: Um cartão pelo número

Acrescenta a rota `GET /cartoes/{numero}`. Acrescenta dois testes:

- `GET /cartoes/3333` responde 200 com `{"numero": 3333, "viagens": 0}`;
- `GET /cartoes/9999` responde 404, e o `detail` é `Não há nenhum cartão com o número 9999.`.

Rever: [Um parâmetro no caminho](08-api-com-fastapi.md#um-parâmetro-no-caminho).

<details>
<summary>Pista</summary>

Procurar um cartão pelo número vai fazer falta noutras rotas, e o 404 também. Onde escreves essa procura uma só vez?

</details>

## Exercício 4: Carregar com validação

Acrescenta a rota `POST /cartoes/{numero}/carregar`. O corpo verifica-se com um modelo do Pydantic, a classe `Carregamento`. Acrescenta quatro testes:

- carregar 5 viagens no 2222 responde 200 com `{"numero": 2222, "viagens": 15}`;
- carregar 0 viagens no 2222 responde 422, e o 2222 continua com 10;
- carregar 51 viagens no 3333 responde 422;
- carregar 45 viagens no 2222 responde 409, o `detail` é `Só cabem mais 40 viagens; pediste 45.`, e o 2222 continua com 10.

Rever: [Literal e Field: as regras de cada campo](08-api-com-fastapi.md#literal-e-field-as-regras-de-cada-campo) e [Uma recusa do jogo passa a 409](08-api-com-fastapi.md#uma-recusa-do-jogo-passa-a-409).

<details>
<summary>Pista</summary>

O 51 e o 45 são os dois recusados pelo `Cartao`, mas com códigos diferentes no contrato. Qual deles podia ser aceite noutro cartão, ou noutro momento?

</details>

## Desafios

### Desafio 1: Validar

Acrescenta a rota `POST /cartoes/{numero}/validar`, que gasta uma viagem e responde 200 com o cartão, ou 409 quando o cartão recusa. Acrescenta dois testes:

- validar o 1111 responde 200 com `{"numero": 1111, "viagens": 1}`;
- depois de duas validações no 1111, a terceira responde 409, e o 1111 fica com 0.

No teste da terceira validação, o cartão do teste nasce com 2 viagens, e o teste só fala com a API.

### Desafio 2: O contrato num teste

Depois do desafio 1, escreve um teste que faz os sete pedidos do exercício 1, pela mesma ordem. O teste guarda os códigos numa lista e confirma-os de uma vez, com as tuas previsões corrigidas. No fim, o teste confirma também as viagens dos três cartões. Acrescenta um segundo teste para um oitavo pedido, `POST /cartoes/9999/carregar` com o corpo `{"viagens": 0}`: o cartão não existe e o corpo está errado. Prevê qual dos dois códigos ganha, e o teste confirma-o.

### Desafio 3: Um cartão novo

Acrescenta a rota `POST /cartoes`, que cria um cartão sem viagens com o número que vem no corpo, como `{"numero": 4321}`, e responde 201 com o cartão. O número de um cartão tem quatro algarismos, de 1000 a 9999, e é único. Os testes:

- criar o 4321 responde 201 com `{"numero": 4321, "viagens": 0}`, e o `GET /cartoes/4321` passa a responder 200;
- criar o 1111 responde 409, com o `detail` `O cartão 1111 já existe.`, e o 1111 continua com 2 viagens;
- criar o 123 responde 422, e a bilheteira continua com três cartões.

### Desafio 4: Os cartões do ficheiro

Este desafio é para quem fez os exercícios 2 e 3 da ficha do tema 07, com o `guardar_cartoes` e o `carregar_cartoes`. A API passa a usar o ficheiro do menu, o `cartoes.json`. Ao arrancar, carrega os cartões dele, se existir, e tem uma rota `POST /cartoes/guardar`, que grava os cartões nele e responde 200 com a lista. Confirma com as duas interfaces: carrega um cartão na página `/docs`, guarda, para o servidor e abre o menu, que mostra o cartão carregado. Os testes da API não podem depender do `cartoes.json` da pasta do projeto. Escreve um teste em que uma aplicação carrega 5 viagens no 2222 e guarda, e outra, com o mesmo ficheiro, mostra o 2222 com 15.

## Critérios de conclusão

- A pasta `cartao-com-api` tem o pacote `cartoes`, com o `api.py`, a pasta `testes`, com o `test_api.py`, e o `respostas.txt`.
- Com o ambiente ativo, `python -m pytest` passa sem falhas, com os sete testes da API dos exercícios 2 a 4.
- Cada teste recebe uma aplicação nova da fixture, e os testes passam juntos e sozinhos.
- O `api.py` não tem nenhuma regra do cartão: as recusas de 409 vêm das exceções do `Cartao`.
- O `respostas.txt` tem os sete códigos do exercício 1, com a razão de cada um.

![Rodapé](../../imagens/rodape.png)
