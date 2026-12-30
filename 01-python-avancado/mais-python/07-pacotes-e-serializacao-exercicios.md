![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Pacotes, serialização e distribuição

Praticas, no cartão de transportes, o pacote, o JSON com a verificação ao carregar, uma janela e a instalação. Os exercícios 1 a 7 são obrigatórios e fazem-se pela ordem. Cada parte treina um bloco do laboratório: podes fazê-la logo a seguir a ele. O projeto fica numa pasta nova, `cartao-em-pacote`, fora da pasta do repositório dos alunos. Para rever: o [guia do tema](07-pacotes-e-serializacao.md) e o [laboratório](07-pacotes-e-serializacao-laboratorio.md).

## O cenário

O cartão é o que escreveste na [ficha do cartão de transportes](../exercicios/05-testes-com-pytest-exercicios-cartao.md) do tema 05. Tem o `Cartao(numero)`, que guarda as viagens que ainda tem, o `carregar(viagens)` e o `validar()`, as três recusas filhas da `ErroDoCartao` e o limite de 50 viagens. Se o teu cartão usa outros nomes nos atributos, usa os teus no lugar de `numero` e `viagens`.

Copia para a pasta nova o teu `cartao.py` e o teu `test_cartao.py`, como ficaram no fim dessa ficha. Cria lá um ambiente virtual, ativa-o e instala o pytest, como na [fase 1 do laboratório](07-pacotes-e-serializacao-laboratorio.md#fase-1-um-ambiente-virtual-isola-as-dependências). Antes de mudares alguma coisa, `python -m pytest` tem de passar sem falhas. Os comandos da ficha correm-se com o ambiente ativo.

A bilheteira trabalha com vários cartões. Nos casos de teste, "os três cartões" são o 1111, com 2 viagens, o 2222, com 10, e o 3333, acabado de criar, sem viagens.

## Um pacote

### Exercício 1: O cartão num pacote

**a)** O cartão passa a ser o pacote `cartoes`, com o código do cartão no `cartoes/cartao.py`. Os testes passam para uma pasta `testes`, ao lado do pacote. Um programa de fora importa do pacote, numa só linha, o `Cartao` e as exceções de que precisa para apanhar as recusas. Os casos, a partir da pasta do projeto:

- `python -m pytest` passa sem falhas, com os testes na pasta `testes`;
- `python -c "from cartoes import Cartao, ErroDoCartao; print(Cartao(1234).viagens)"` escreve `0`.

**b)** O programa do fim do `cartao.py`, o que está por baixo do `if __name__ == "__main__":`, passa a ser o programa do pacote. O caso:

- `python -m cartoes` mostra as mesmas linhas que o `python3 cartao.py` mostrava antes.

Rever: [Um pacote é uma pasta com um `__init__.py`](07-pacotes-e-serializacao.md#um-pacote-é-uma-pasta-com-um-__init__py) e [Os testes ficam numa pasta à parte](07-pacotes-e-serializacao.md#os-testes-ficam-numa-pasta-à-parte). Para os imports e o programa: [Dentro do pacote, os imports levam um ponto](07-pacotes-e-serializacao.md#dentro-do-pacote-os-imports-levam-um-ponto), [O `__init__.py` junta as classes principais](07-pacotes-e-serializacao.md#o-__init__py-junta-as-classes-principais) e [O `__main__.py` é o programa do pacote](07-pacotes-e-serializacao.md#o-__main__py-é-o-programa-do-pacote).

<details>
<summary>Pista</summary>

O programa do pacote importa o cartão de dentro do pacote, e os testes importam-no de fora. Que forma de `import` usa cada um?

</details>

## Guardar e carregar

### Exercício 2: Guardar os cartões

**a)** No ficheiro `cartoes/ficheiro.py`, escreve a função `cartao_para_dicionario(cartao)`, que devolve um dicionário só com o número e as viagens. O caso, num ficheiro novo, `testes/test_ficheiro.py`:

- o cartão 2222, com 10 viagens, dá `{"numero": 2222, "viagens": 10}`.

**b)** Escreve a função `guardar_cartoes(cartoes, caminho)`, que grava uma lista de cartões num ficheiro JSON. O `caminho` é um `Path`. Com os três cartões, e partido em linhas como no laboratório, o ficheiro fica assim:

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

Os casos, cada um com a sua pasta temporária:

- com os três cartões, o ficheiro lido com o `json.loads` é igual à lista `[{"numero": 1111, "viagens": 2}, {"numero": 2222, "viagens": 10}, {"numero": 3333, "viagens": 0}]`;
- com os três cartões, o texto do ficheiro tem mais de uma linha;
- com uma lista vazia, o ficheiro lido é `[]`.

Rever: [Serializar é escrever um objeto como texto](07-pacotes-e-serializacao.md#serializar-é-escrever-um-objeto-como-texto), [Um caminho é um objeto `Path`](07-pacotes-e-serializacao.md#um-caminho-é-um-objeto-path) e [Testar a ida e volta numa pasta temporária](07-pacotes-e-serializacao.md#testar-a-ida-e-volta-numa-pasta-temporária).

<details>
<summary>Pista</summary>

No ginásio, o que ia para o ficheiro era um dicionário, o do treinador. Aqui, o que vai para o ficheiro é a lista. Que forma tem cada elemento dela?

</details>

### Exercício 3: Carregar os cartões

Por agora, o ficheiro tem a forma certa. As verificações ficam para o exercício 4.

**a)** Escreve a função `cartao_de_dicionario(dados)`, que cria um cartão a partir de um dicionário. O cartão cria-se pelos métodos de sempre, para as regras dele se aplicarem também ao que vem do ficheiro. Os casos:

- `{"numero": 2222, "viagens": 10}` dá o cartão 2222, com 10 viagens;
- `{"numero": 3333, "viagens": 0}` dá o cartão 3333, com 0 viagens;
- `{"numero": 1111, "viagens": 51}` é recusado com a `LimiteUltrapassado`, a recusa do próprio cartão;
- `{"numero": 1111, "viagens": -3}` é recusado com a `CarregamentoInvalido`.

**b)** Escreve a função `carregar_cartoes(caminho)`, que lê o ficheiro e devolve a lista de cartões. O caso:

- os três cartões, guardados e carregados outra vez, dão três cartões com os mesmos números e as mesmas viagens, pela mesma ordem.

Rever: [Desserializar é reconstruir e verificar](07-pacotes-e-serializacao.md#desserializar-é-reconstruir-e-verificar) e [Testar a ida e volta numa pasta temporária](07-pacotes-e-serializacao.md#testar-a-ida-e-volta-numa-pasta-temporária).

<details>
<summary>Pista</summary>

As viagens do ficheiro podem ir direitas ao atributo, ou passar por um método do cartão. Qual dos dois caminhos dá as duas recusas? E o que faz esse método com 0 viagens?

</details>

### Exercício 4: Recusar um ficheiro estragado

O ficheiro pode ter sido mudado à mão. O `carregar_cartoes` passa a recusar um ficheiro que não tem a forma certa, com uma exceção nova, a `FicheiroInvalido`, filha da `ErroDoCartao`. Fica no `cartao.py`, ao lado das outras, e o `__init__.py` também a junta. A mensagem diz o que está mal. São recusados com ela os ficheiros que têm isto:

- `[{numero: 1111}]`, que não é JSON;
- `{}`, que não é uma lista;
- `[1111]`, em que o cartão não é um dicionário;
- `[{"numero": "1111", "viagens": 2}]` e `[{"numero": 1111, "viagens": "2"}]`, com um texto no lugar de um número;
- `[{"numero": true, "viagens": 2}]` e `[{"numero": 1111, "viagens": true}]`;
- `[{"viagens": 2}]` e `[{"numero": 1111}]`, em que falta um campo.

O ficheiro `[{"numero": 1111, "viagens": 51}]` tem a forma certa, e continua a ser recusado com a `LimiteUltrapassado`.

Rever: [Desserializar é reconstruir e verificar](07-pacotes-e-serializacao.md#desserializar-é-reconstruir-e-verificar).

<details>
<summary>Pista</summary>

Faz as perguntas pela ordem: o texto é JSON, é uma lista, e cada elemento dela é o quê? Só no fim perguntas pelos campos. Nos testes, só muda o texto do ficheiro: uma função que o escreve e confirma a recusa poupa-te a repetição.

</details>

## Uma janela

### Exercício 5: A janela que não muda

Um colega escreveu a janela de um cartão com 3 viagens. Guarda-a no `cartoes/janela.py`:

```python
"""cartoes/janela.py: a janela de um cartão."""

import tkinter as tk

from .cartao import Cartao


class JanelaDoCartao:
    """A janela de um cartão: as viagens, uma linha de mensagens e um botão."""

    def __init__(self, raiz, cartao):
        """Cria os elementos na raiz e mostra as viagens do cartão."""
        self.cartao = cartao
        self.texto = f"Viagens: {cartao.viagens}"
        raiz.title(f"Cartão {cartao.numero}")
        self.etiqueta = tk.Label(raiz, text="")
        self.etiqueta.pack(padx=60, pady=10)
        self.mensagem = tk.Label(raiz, text="", wraplength=380)
        self.mensagem.pack(pady=10)
        tk.Button(raiz, text="Validar", command=self.validar).pack(pady=10)
        self.mostrar()

    def mostrar(self):
        """Escreve as viagens que o cartão tem."""
        self.etiqueta.config(text=self.texto)

    def validar(self):
        """Valida uma viagem e volta a mostrar o cartão."""
        self.cartao.validar()
        self.mostrar()


def main():
    """Abre a janela de um cartão com 3 viagens."""
    cartao = Cartao(1234)
    cartao.carregar(3)
    raiz = tk.Tk()
    JanelaDoCartao(raiz, cartao)
    raiz.mainloop()


if __name__ == "__main__":
    main()
```

Corre-a com `python -m cartoes.janela`. A janela abre com `Viagens: 3`, como devia, mas continua com 3 depois de um clique em "Validar", e de outro. Nos três primeiros cliques, não aparece nenhum erro no terminal. Encontra a causa e corrige-a. No fim, cada clique em "Validar" tira uma viagem ao número que a janela mostra.

No fim do ficheiro, escreve o relatório do erro em três linhas de comentário: `# Caso:`, com o que devia aparecer e o que apareceu, `# Causa:` e `# Mudei:`.

Rever: [Um botão recebe o método, sem parênteses](07-pacotes-e-serializacao.md#um-botão-recebe-o-método-sem-parênteses) e [A janela só mostra o que o domínio decide](07-pacotes-e-serializacao.md#a-janela-só-mostra-o-que-o-domínio-decide).

<details>
<summary>Pista</summary>

Escreve `print(self.cartao.viagens, self.texto)` no fim do método `validar`, e carrega no botão. Qual dos dois muda?

</details>

### Exercício 6: Carregar viagens na janela

Continuas a janela do exercício 5.

**a)** Com o cartão sem viagens, um clique em "Validar" escreve um traceback no terminal, e a janela não diz nada. A recusa passa a aparecer na linha das mensagens, com `Recusado:` e a mensagem da exceção.

**b)** A janela ganha um campo e o botão "Carregar", que junta ao cartão as viagens escritas no campo.

Depois de uma ação aceite, a linha das mensagens fica vazia. Os casos, com a janela acabada de abrir e pela ordem:

| O que fazes | As viagens | A mensagem |
| --- | --- | --- |
| Três cliques em "Validar" | `Viagens: 0` | vazia |
| Mais um clique em "Validar" | `Viagens: 0` | `Recusado: O cartão 1234 não tem viagens.` |
| `10` no campo, e "Carregar" | `Viagens: 10` | vazia |
| `dez` no campo, e "Carregar" | `Viagens: 10` | `As viagens são um número inteiro.` |
| `45` no campo, e "Carregar" | `Viagens: 10` | `Recusado: Só cabem mais 40 viagens; pediste 45.` |
| Um clique em "Validar" | `Viagens: 9` | vazia |
| `0` no campo, e "Carregar" | `Viagens: 9` | `Recusado: Não se carregam 0 viagens.` |

As mensagens a seguir a `Recusado:` são as das tuas exceções, e podem ser outras. A janela não decide nenhuma regra do cartão.

Rever: [Um formulário lê o que o utilizador escreve](07-pacotes-e-serializacao.md#um-formulário-lê-o-que-o-utilizador-escreve) e [A janela só mostra o que o domínio decide](07-pacotes-e-serializacao.md#a-janela-só-mostra-o-que-o-domínio-decide).

<details>
<summary>Pista</summary>

As recusas do cartão têm todas a mesma mãe. O texto que não é um número dá outra exceção, do Python. De quantos `except` precisa o método do botão novo?

</details>

## Instalar

### Exercício 7: Instalar o pacote

**a)** Escreve o `pyproject.toml` do pacote. Chama-se `cartoes`, na versão `0.1.0`, com uma descrição tua, e precisa do Python 3.9 ou mais recente. A instalação não leva os testes. Os casos:

- `python -m pip install .`, na pasta do projeto, acaba em `Successfully installed cartoes-0.1.0`;
- `python -m pip show cartoes` mostra a versão `0.1.0` e a tua descrição;
- na pasta de cima, `python -c "from cartoes import Cartao; print(Cartao(1234).viagens)"` escreve `0`.

**b)** A instalação passa a criar também o comando `cartoes`, que corre o programa do exercício 1 b). Para isso, o programa tem de estar numa função `main`, sem argumentos. Os casos, depois de instalares outra vez:

- na pasta de cima, o comando `cartoes` mostra as seis linhas do programa, uma só vez;
- `python -m cartoes`, na pasta do projeto, continua a mostrá-las, também uma só vez.

Rever: [O `pyproject.toml` é a ficha do pacote](07-pacotes-e-serializacao.md#o-pyprojecttoml-é-a-ficha-do-pacote) e [Um ponto de entrada é um comando](07-pacotes-e-serializacao.md#um-ponto-de-entrada-é-um-comando).

<details>
<summary>Pista</summary>

O comando importa um módulo e chama uma função dele. Em que módulo está a tua `main`? Se as linhas aparecerem duas vezes, alguém chama a função também quando o módulo é importado. O que faz o `if __name__` num caso destes?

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
- uma opção que não existe, com a linha `Opção desconhecida.`;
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

No fim, junta ao `pyproject.toml` o comando `cartoes-menu`, que abre o menu, e instala outra vez.

Rever: [O menu só pergunta e mostra](07-pacotes-e-serializacao.md#o-menu-só-pergunta-e-mostra) e [Um ponto de entrada é um comando](07-pacotes-e-serializacao.md#um-ponto-de-entrada-é-um-comando).

<details>
<summary>Pista</summary>

Faz o menu uma opção de cada vez, a começar pela 1 e pela 0. A 2 e a 3 começam pela mesma pergunta: escreve-a uma só vez, numa função que devolve o cartão, ou `None` se ele não existir.

</details>

### Desafio 2: Um número de cartão repetido

O número de um cartão é único. Um ficheiro com dois cartões com o mesmo número é recusado com a `FicheiroInvalido`, com uma mensagem que diz o número repetido. Escreve o teste, com um ficheiro de três cartões: o 1111, com 2 viagens, o 2222, com 10, e outra vez o 1111, com 5. O teste confirma também o número na mensagem.

Rever: [Desserializar é reconstruir e verificar](07-pacotes-e-serializacao.md#desserializar-é-reconstruir-e-verificar).

<details>
<summary>Pista</summary>

As verificações do exercício 4 olham para um cartão de cada vez. Esta precisa de se lembrar de quê?

</details>

### Desafio 3: O histórico também vai para o ficheiro

Este desafio é para quem fez a [ficha do tema 06](06-iteracao-e-geradores-exercicios.md), em que o cartão guarda o histórico dos movimentos. Faz este desafio numa cópia da pasta do projeto, porque os testes que comparam as viagens do ficheiro deixam de servir. Troca o código do `cartoes/cartao.py` pelo dessa ficha, e volta a pôr lá a `FicheiroInvalido`. O ficheiro passa a guardar, para cada cartão, o número e o histórico, em vez das viagens: `{"numero": 5678, "historico": [10, -1, -1, 5]}`. Ao carregar, o cartão refaz-se repetindo os movimentos, pela ordem, com os métodos de sempre. Os testes:

- o cartão do cenário da ficha 06, guardado e carregado, tem o histórico `[10, -1, -1, 5]` e 13 viagens;
- `[{"numero": 5678, "historico": [-1]}]` é recusado com a recusa do próprio cartão, a `SemViagens`;
- `[{"numero": 5678, "historico": [0]}]` é recusado com a `FicheiroInvalido`, porque nenhum movimento vale 0;
- `[{"numero": 5678, "historico": [5, -2]}]` também, porque uma validação gasta sempre uma só viagem.

Rever: [Serializar é escrever um objeto como texto](07-pacotes-e-serializacao.md#serializar-é-escrever-um-objeto-como-texto) e [Desserializar é reconstruir e verificar](07-pacotes-e-serializacao.md#desserializar-é-reconstruir-e-verificar).

<details>
<summary>Pista</summary>

Que método do cartão deu cada movimento? Um número positivo veio de um, e o -1 de outro.

</details>

## Critérios de conclusão

- A pasta `cartao-em-pacote` tem o `pyproject.toml`, a pasta `cartoes` e a pasta `testes`, com os dois ficheiros de testes.
- A pasta `cartoes` tem o `__init__.py`, o `__main__.py`, o `cartao.py`, o `ficheiro.py` e o `janela.py`.
- `python -m pytest` passa sem falhas, com os casos dos exercícios 2 a 4.
- O comando `cartoes` mostra as seis linhas do programa, uma só vez, em qualquer pasta.
- O `cartoes/janela.py` acaba com o relatório do exercício 5, em três linhas.
- A janela mostra o que a tabela do exercício 6 diz, e nem ela nem o `ficheiro.py` decidem as regras do cartão.

![Rodapé](../../imagens/rodape.png)
