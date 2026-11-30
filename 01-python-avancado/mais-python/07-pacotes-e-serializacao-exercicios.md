![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Pacotes, serialização e distribuição

Praticas, no cartão de transportes, o pacote e o JSON com a verificação ao carregar; os desafios acrescentam um menu e a instalação com um comando. Os exercícios 1 a 3 são obrigatórios. Guardas tudo numa pasta nova, `cartao-em-pacote`, fora da pasta do repositório dos alunos, e entregas essa pasta sem a `.venv`, como o professor indicar. Para rever: o [guia do tema](07-pacotes-e-serializacao.md) e o [laboratório](07-pacotes-e-serializacao-laboratorio.md).

## O cenário

O cartão é o que escreveste na [ficha do cartão de transportes](../exercicios/05-testes-com-pytest-exercicios-cartao.md) do tema 05. Tem o `Cartao(numero)`, que guarda as viagens que ainda tem, o `carregar(viagens)` e o `validar()`, as três recusas filhas da `ErroDoCartao` e o limite de 50 viagens. Nesta ficha, as viagens chamam-se `viagens`; se no teu cartão o atributo tiver outro nome, usa o teu. Copia o teu `cartao.py` e o teu `test_cartao.py` para a pasta `cartao-em-pacote`. Vêm da pasta da última ficha do cartão que fizeste: a `cartao-com-geradores`, do tema 06, a `cartao-idiomatico`, do tema 02, ou a `cartao-de-transportes`, do tema 05.

Antes de mudares alguma coisa, cria na pasta um ambiente virtual, ativa-o e instala lá o pytest, como na [fase 1 do laboratório](07-pacotes-e-serializacao-laboratorio.md#fase-1-um-ambiente-virtual-isola-as-dependências). Com o ambiente ativo, `python -m pytest` tem de passar sem falhas.

A bilheteira trabalha com vários cartões, e nesta ficha usa estes três, a que se chama "os três cartões":

| Número | Viagens |
| --- | ---: |
| 1111 | 2 |
| 2222 | 10 |
| 3333 | 0 |

## Exercício 1: O cartão num pacote

O cartão passa a ser o pacote `cartoes`, com o código do cartão no `cartoes/cartao.py`. Os testes passam para uma pasta `testes`, ao lado do pacote. O programa do fim do `cartao.py`, o que está por baixo do `if __name__ == "__main__":`, passa a ser o programa do pacote. Um programa de fora importa do pacote, numa só linha, o `Cartao` e as exceções de que precisa para apanhar as recusas.

Os casos que confirmam o exercício, a partir da pasta do projeto, com o ambiente ativo:

- `python -m pytest` passa sem falhas, com os testes na pasta `testes`;
- `python -m cartoes` mostra as mesmas linhas que o `python3 cartao.py` mostrava antes;
- `python -c "from cartoes import Cartao, ErroDoCartao; print(Cartao(1234).viagens)"` escreve `0`.

Rever: [Um pacote é uma pasta com um `__init__.py`](07-pacotes-e-serializacao.md#um-pacote-é-uma-pasta-com-um-__init__py), [O `__init__.py` junta as classes principais](07-pacotes-e-serializacao.md#o-__init__py-junta-as-classes-principais) e [O `__main__.py` é o programa do pacote](07-pacotes-e-serializacao.md#o-__main__py-é-o-programa-do-pacote).

<details>
<summary>Pista</summary>

O programa do pacote importa o cartão de dentro do pacote, e os testes importam-no de fora. Que forma de `import` usa cada um?

</details>

## Exercício 2: Guardar os cartões

No ficheiro `cartoes/ficheiro.py`, escreve a função `guardar_cartoes(cartoes, caminho)`, que grava uma lista de cartões num ficheiro JSON. O `caminho` é um `Path`. O ficheiro tem uma lista, com um objeto por cartão, só com o número e as viagens. Com os três cartões, e partido em linhas como no laboratório, o ficheiro fica assim:

```json
[
  {
    "numero": 1111,
    "viagens": 2
  },
  {
    "numero": 2222,
    "viagens": 10
  },
  {
    "numero": 3333,
    "viagens": 0
  }
]
```

Escreve os testes num ficheiro novo, `testes/test_ficheiro.py`, cada um com a sua pasta temporária:

- com os três cartões, o ficheiro lido com o `json.loads` é igual à lista `[{"numero": 1111, "viagens": 2}, {"numero": 2222, "viagens": 10}, {"numero": 3333, "viagens": 0}]`;
- com uma lista vazia, o ficheiro lido com o `json.loads` é `[]`.

Rever: [Serializar é escrever um objeto como texto](07-pacotes-e-serializacao.md#serializar-é-escrever-um-objeto-como-texto) e [Um caminho é um objeto `Path`](07-pacotes-e-serializacao.md#um-caminho-é-um-objeto-path).

<details>
<summary>Pista</summary>

No ginásio, o que ia para o ficheiro era um dicionário, o do treinador. Aqui, o que vai para o ficheiro é a lista. Que forma tem cada elemento dela?

</details>

## Exercício 3: Carregar os cartões, com verificação

No mesmo ficheiro, escreve a função `carregar_cartoes(caminho)`, que lê o ficheiro e devolve a lista de cartões. Um ficheiro com problemas é recusado com uma exceção nova, a `FicheiroInvalido`, filha da `ErroDoCartao`, com uma mensagem que diz o que está mal. Os cartões criam-se pelos métodos de sempre, para as regras do cartão se aplicarem também ao que vem do ficheiro.

Acrescenta ao `testes/test_ficheiro.py` um teste para cada caso:

- os três cartões, guardados e carregados outra vez, dão três cartões com os mesmos números e as mesmas viagens, pela mesma ordem;
- `[{"numero": "1111", "viagens": 2}]`, com o número em texto, é recusado com a `FicheiroInvalido`;
- `[{"numero": 1111, "viagens": true}]` é recusado com a `FicheiroInvalido`;
- `[{numero: 1111}]`, que não é JSON, é recusado com a `FicheiroInvalido`;
- `[{"numero": 1111, "viagens": 51}]` é recusado com a `LimiteUltrapassado`, a recusa do próprio cartão.

Rever: [Desserializar é reconstruir e verificar](07-pacotes-e-serializacao.md#desserializar-é-reconstruir-e-verificar) e [Testar a ida e volta numa pasta temporária](07-pacotes-e-serializacao.md#testar-a-ida-e-volta-numa-pasta-temporária).

<details>
<summary>Pista</summary>

As viagens do ficheiro podem ir direitas ao atributo, ou passar por um método do cartão. Qual dos dois caminhos faz o último caso de teste dar a `LimiteUltrapassado`?

</details>

## Desafios

### Desafio 1: O menu da bilheteira

Queremos um menu, no terminal, para a bilheteira tratar dos cartões. Quando o menu começa, carrega os cartões do ficheiro `cartoes.json` da pasta de onde se corre; se o ficheiro não existir, começa com os três cartões. O menu fica no `cartoes/menu.py`, com uma função `main`, e corre-se com `python -m cartoes.menu`.

As opções aparecem assim, antes de cada pergunta:

```text

1. Ver os cartões
2. Carregar um cartão
3. Validar um cartão
4. Guardar os cartões
0. Sair
```

Deves poder:

- ver os cartões, um por linha, como `  Cartão 1111: 2 viagens`;
- carregar viagens num cartão, dado o número dele;
- validar uma viagem num cartão, dado o número dele;
- nas duas opções, dar primeiro o número do cartão: se ele não existir, o menu diz que não há, e não pede as viagens;
- depois de um carregamento ou de uma validação aceites, ver a linha do cartão, como na opção 1;
- guardar os cartões no `cartoes.json`, com a linha `Cartões guardados em cartoes.json.`;
- sair, com a linha `Até à próxima!`.

O programa recusa:

- o que o cartão recusa, com a linha `Recusado:` e a mensagem da exceção, e o cartão fica como estava;
- um número de cartão que não está na lista, com a linha `Não há nenhum cartão com o número 9999.`, para o número 9999;
- um número mal escrito, como `dez`, com a linha `Escreve um número inteiro.`, e pergunta outra vez;
- um ficheiro `cartoes.json` com problemas, com a linha `Não foi possível carregar os cartões:` e a mensagem, e o menu acaba. Um cartão com mais de 50 viagens no ficheiro também conta: o próprio cartão recusa-o, e o menu mostra a mensagem dele.

Sem o `cartoes.json`, uma sessão que escolhe as opções 2, 3, 3 e 1 mostra isto. Aparece o que se escreve a seguir a cada pergunta, e não aparecem as linhas das opções:

```text
Escolhe uma opção: 2
Número do cartão: 2222
Viagens: 45
Recusado: Só cabem mais 40 viagens; pediste 45.
Escolhe uma opção: 3
Número do cartão: 9999
Não há nenhum cartão com o número 9999.
Escolhe uma opção: 3
Número do cartão: 3333
Recusado: O cartão 3333 não tem viagens.
Escolhe uma opção: 1
  Cartão 1111: 2 viagens
  Cartão 2222: 10 viagens
  Cartão 3333: 0 viagens
```

A mensagem da `SemViagens` é a do teu cartão, e pode ser outra. Nenhuma linha do menu decide uma regra do cartão: o limite, as viagens que faltam e os carregamentos inválidos ficam no `Cartao`.

Rever: [O menu só pergunta e mostra](07-pacotes-e-serializacao.md#o-menu-só-pergunta-e-mostra).

<details>
<summary>Pista</summary>

Experimenta o 9999 na opção 2 e na 3.

</details>

### Desafio 2: Instalar o pacote, com um comando

Este desafio usa o menu do desafio 1. Escreve o `pyproject.toml` do pacote. O pacote chama-se `cartoes`, na versão `0.1.0`, com uma descrição tua, e precisa do Python 3.9 ou mais recente. A instalação cria o comando `cartoes-menu`, que abre o menu do desafio 1, e não leva os testes.

Os casos que confirmam o exercício, com o ambiente ativo:

- `python -m pip install .`, na pasta do projeto, acaba em `Successfully installed cartoes-0.1.0`;
- `python -m pip show cartoes` mostra a versão `0.1.0` e a tua descrição;
- na pasta de cima, onde não há nenhum `cartoes.json`, o comando `cartoes-menu` abre o menu, e a opção 1 mostra os três cartões.

Rever: [O `pyproject.toml` é a ficha do pacote](07-pacotes-e-serializacao.md#o-pyprojecttoml-é-a-ficha-do-pacote) e [Um ponto de entrada é um comando](07-pacotes-e-serializacao.md#um-ponto-de-entrada-é-um-comando).

<details>
<summary>Pista</summary>

Um ponto de entrada chama uma função sem argumentos. Qual das funções do teu pacote faz o menu inteiro?

</details>

### Desafio 3: O histórico também vai para o ficheiro

Este desafio é para quem fez a [ficha do tema 06](06-iteracao-e-geradores-exercicios.md), em que o cartão guarda o histórico dos movimentos. O ficheiro passa a guardar, para cada cartão, o número e o histórico, em vez das viagens: `{"numero": 5678, "historico": [10, -1, -1, 5]}`. Ao carregar, o cartão refaz-se repetindo os movimentos, pela ordem, com os métodos de sempre. Os testes:

- o cartão do cenário da ficha 06, guardado e carregado, tem o histórico `[10, -1, -1, 5]` e 13 viagens;
- `[{"numero": 5678, "historico": [-1]}]` é recusado com a recusa do próprio cartão, a `SemViagens`;
- `[{"numero": 5678, "historico": [0]}]` é recusado com a `FicheiroInvalido`, porque nenhum movimento vale 0.

### Desafio 4: Um número de cartão repetido

O número de um cartão é único. Um ficheiro com dois cartões com o mesmo número é recusado com a `FicheiroInvalido`, com uma mensagem que diz o número repetido. Escreve o teste, com o ficheiro `[{"numero": 1111, "viagens": 2}, {"numero": 1111, "viagens": 5}]`.

## Critérios de conclusão

- A pasta `cartao-em-pacote` tem a pasta `cartoes`, com o `__init__.py`, o `__main__.py`, o `cartao.py` e o `ficheiro.py`, e a pasta `testes`, com os dois ficheiros de testes.
- Com o ambiente ativo, `python -m pytest` passa sem falhas, com os testes dos exercícios 2 e 3.
- O `python -m cartoes` mostra as linhas do programa do cartão.
- O `carregar_cartoes` recusa os quatro ficheiros do exercício 3.

![Rodapé](../../imagens/rodape.png)
