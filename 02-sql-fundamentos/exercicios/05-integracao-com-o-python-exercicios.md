![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Integração com o Python

Praticas os programas em Python que usam uma base de dados, com o psycopg, os parâmetros, as transações e um utilizador da base só para eles. Os exercícios 1 a 13 são obrigatórios. Trabalhas na pasta do projeto, com todo o SQL no `torneio_repositorio.py` e um programa por exercício, com o nome que o enunciado diz. Para rever: o [guia do tema](../05-integracao-com-o-python.md) e o [laboratório](../laboratorios/05-integracao-com-o-python-laboratorio.md).

## O cenário

O torneio é o da [ficha do tema 04](04-join-e-agregacao-introdutorios-exercicios.md#o-cenário), com cinco equipas, nove jogadores e sete partidas, três delas por jogar. Antes de começares, reconstrói a base `torneio`, com o `\i torneio.sql` e o `\i torneio-dados.sql`. Os resultados esperados são os desta base, com os exercícios feitos por ordem.

Os programas do torneio não usam o `.env` do ginásio, que liga à base `ginasio`. Usam um ficheiro próprio, o `torneio.env`, na pasta do projeto, com estas linhas e a palavra-passe do `postgres` a seguir ao `PGPASSWORD=`:

```text
PGHOST=127.0.0.1
PGPORT=5433
PGDATABASE=torneio
PGUSER=postgres
PGPASSWORD=
```

O `torneio.env` tem uma palavra-passe e não vai para o Git: acrescenta uma linha `torneio.env` ao teu `.gitignore`. O `carregar_env` e o `ligar` do torneio são os do teu `repositorio.py`, copiados para o `torneio_repositorio.py`.

## Do Python à base de dados

### Exercício 1: O resumo do torneio

O `torneio_resumo.py` diz quantas equipas e quantos jogadores há no torneio, e mostra o nome de cada equipa, pela ordem do `id`:

```text
O torneio tem 5 equipas e 9 jogadores.
Raposas
Tubarões
Lobos
Águias
Corujas
```

Rever: [O programa lê a ligação do .env](../05-integracao-com-o-python.md#o-programa-lê-a-ligação-do-env), [O psycopg abre a ligação](../05-integracao-com-o-python.md#o-psycopg-abre-a-ligação) e [O cursor corre a consulta e traz as linhas](../05-integracao-com-o-python.md#o-cursor-corre-a-consulta-e-traz-as-linhas).

<details>
<summary>Pista</summary>

Se aparece `relation "equipas" does not exist`, o programa está ligado à base `ginasio`. Confirma que ficheiro o `carregar_env` está a ler. Se o resumo dá 4 equipas e 8 jogadores, o teu `torneio-dados.sql` ainda não tem as linhas novas da ficha do tema 04.

</details>

### Exercício 2: As partidas por jogar

O `torneio_calendario.py` mostra as partidas por jogar, da mais próxima para a mais distante, com a data e as duas equipas. Na mesma data, o número da partida desempata:

```text
12/12/2026: Tubarões - Raposas
13/12/2026: Raposas - Lobos
13/12/2026: Águias - Tubarões
```

Rever: [O cursor corre a consulta e traz as linhas](../05-integracao-com-o-python.md#o-cursor-corre-a-consulta-e-traz-as-linhas), [A mesma tabela duas vezes](../04-join-e-agregacao-introdutorios.md#a-mesma-tabela-duas-vezes) e [O IS NULL encontra o que não tem valor](../03-dml-e-consultas-com-contexto.md#o-is-null-encontra-o-que-não-tem-valor).

## Os valores entram como parâmetros

### Exercício 3: Quem é este jogador

O `torneio_jogador.py` pergunta um nome no jogo e diz o nome verdadeiro:

| O utilizador escreve | O programa mostra |
| --- | --- |
| `raio` | `raio é Inês Faria.` |
| `fantasma` | `Não há nenhum jogador chamado fantasma.` |
| `x' OR '1'='1` | `Não há nenhum jogador chamado x' OR '1'='1.` |

Rever: [O %s passa o valor à parte](../05-integracao-com-o-python.md#o-s-passa-o-valor-à-parte) e [O cursor corre a consulta e traz as linhas](../05-integracao-com-o-python.md#o-cursor-corre-a-consulta-e-traz-as-linhas).

### Exercício 4: Os jogadores de uma equipa

O `torneio_equipa.py` pergunta o nome de uma equipa e mostra os jogadores dela, um por linha, pela ordem do nome no jogo. Se a equipa não tiver jogadores, ou não existir, diz que não há nenhum:

| O utilizador escreve | O programa mostra |
| --- | --- |
| `Águias` | `nina, Carolina Dias` e `sombra, Tiago Neves` |
| `Corujas` | `Nenhum jogador na equipa Corujas.` |
| `Lobos' OR '1'='1` | `Nenhum jogador na equipa Lobos' OR '1'='1.` |

Rever: [O %s passa o valor à parte](../05-integracao-com-o-python.md#o-s-passa-o-valor-à-parte) e [O JOIN com o WHERE e o ORDER BY](../04-join-e-agregacao-introdutorios.md#o-join-com-o-where-e-o-order-by).

### Exercício 5: O programa que não diz nada

No exercício 4, um colega escreveu assim a parte da equipa sem jogadores. A variável `jogadores` tem o que o `fetchall` devolveu:

```python
    if jogadores is None:
        print(f"Nenhum jogador na equipa {equipa}.")
```

Com as Águias, o programa dele funciona. Com as Corujas, não escreve nada, e também não dá erro. Encontra a causa e escreve, no fim do teu `torneio_equipa.py`, três linhas sobre o erro do colega:

```python
# Caso: o que devia aparecer e o que apareceu.
# Causa: porque é que acontece.
# Mudei: a linha, antes e depois.
```

Rever: [O cursor corre a consulta e traz as linhas](../05-integracao-com-o-python.md#o-cursor-corre-a-consulta-e-traz-as-linhas).

## Mudar dados a partir do Python

### Exercício 6: O resultado de uma partida

O `torneio_resultado.py` guarda o resultado de uma partida que acabou. Pergunta o número da partida, os pontos da equipa da casa, os pontos da equipa de fora e a duração, em minutos:

| O utilizador escreve | O programa mostra |
| --- | --- |
| a partida `2`, `8` pontos, `11` pontos e `75` minutos | `Resultado da partida 2 guardado: 8 a 11, em 75 minutos.` |

Confirma com o `torneio_calendario.py`: aparecem só as duas partidas de 13 de dezembro. Depois, no `psql`, corre `SELECT * FROM partidas ORDER BY id;`. Na partida 2, cada número está na sua coluna, e as outras partidas ficaram como estavam.

Rever: [O INSERT do Python precisa do commit](../05-integracao-com-o-python.md#o-insert-do-python-precisa-do-commit). Para veres um `UPDATE` com parâmetros: o primeiro de [Uma operação com várias mudanças faz-se numa transação](../05-integracao-com-o-python.md#uma-operação-com-várias-mudanças-faz-se-numa-transação).

### Exercício 7: Um jogador novo

O `torneio_novo_jogador.py` inscreve um jogador numa equipa que já existe. Pergunta o nome no jogo, o nome verdadeiro e o nome da equipa. Se a equipa não existir, diz que não há nenhuma com esse nome, e nada muda na base:

| O utilizador escreve, por esta ordem | O programa mostra |
| --- | --- |
| `fantasma`, `Hugo Reis` e `Gaivotas` | `Não há nenhuma equipa chamada Gaivotas. Nada mudou.` |
| `trovao`, `Hugo Reis` e `Corujas` | `trovao entrou na equipa Corujas.` |

Confirma com o `torneio_equipa.py`: as Corujas têm agora o `trovao`.

Rever: [O INSERT do Python precisa do commit](../05-integracao-com-o-python.md#o-insert-do-python-precisa-do-commit) e [As funções do repositório](../05-integracao-com-o-python.md#as-funções-do-repositório).

### Exercício 8: As recusas da base

Quando a base recusa uma mudança, ou quando o servidor está parado, os programas dos exercícios 6 e 7 mostram um traceback. Muda-os para escreverem uma frase, sem mudarem nada na base:

| O utilizador escreve | O programa mostra |
| --- | --- |
| no `torneio_novo_jogador.py`, `kiko`, `Kiko Nunes` e `Águias` | `Já há um jogador chamado kiko. Nada mudou.` |
| no `torneio_resultado.py`, a partida `6`, `10` pontos, `4` pontos e `95` minutos | `Os pontos não podem ser negativos, e a duração vai de 1 a 90 minutos. Nada mudou.` |
| no `torneio_resultado.py`, a partida `6`, `-3` pontos, `4` pontos e `50` minutos | a mesma frase |
| em qualquer dos dois, com o servidor parado pelo `docker compose stop` | `Não foi possível ligar à base. Confirma o servidor e o ficheiro torneio.env.` |

No fim, arranca o servidor outra vez, com `docker compose up -d`. Os programas dos exercícios 9 a 11 respondem da mesma maneira ao servidor parado.

Rever: [Um erro da base chega ao utilizador como uma mensagem](../05-integracao-com-o-python.md#um-erro-da-base-chega-ao-utilizador-como-uma-mensagem).

### Exercício 9: O resultado na partida errada

O resultado que guardaste na partida 2 era, afinal, o da partida 6. O `torneio_correcao.py` pergunta a partida errada, a partida certa e o resultado. Primeiro, deixa a errada outra vez por jogar; depois, guarda o resultado na certa. Ou ficam as duas mudanças, ou nenhuma:

| O utilizador escreve | O programa mostra |
| --- | --- |
| a errada `2`, a certa `6`, `8` pontos, `11` pontos e `95` minutos | `Os pontos não podem ser negativos, e a duração vai de 1 a 90 minutos. Nada mudou.` |
| a errada `2`, a certa `6`, `8` pontos, `11` pontos e `75` minutos | `O resultado passou da partida 2 para a partida 6.` |

Confirma no `psql`, com `SELECT * FROM partidas ORDER BY id;`. A seguir ao primeiro pedido, a partida 2 ainda tem o resultado. A seguir ao segundo, a 2 não tem pontos nem duração, e a 6 tem 8, 11 e 75.

Rever: [Uma operação com várias mudanças faz-se numa transação](../05-integracao-com-o-python.md#uma-operação-com-várias-mudanças-faz-se-numa-transação) e [Um erro da base chega ao utilizador como uma mensagem](../05-integracao-com-o-python.md#um-erro-da-base-chega-ao-utilizador-como-uma-mensagem).

### Exercício 10: A equipa que desiste

O `torneio_desistencia.py` pergunta o nome de uma equipa e tira-a do torneio, com os jogadores dela. Uma equipa com partidas não pode sair: a base recusa, e a equipa fica como estava, com os jogadores todos.

| O utilizador escreve | O programa mostra |
| --- | --- |
| `Gaivotas` | `Não há nenhuma equipa chamada Gaivotas. Nada mudou.` |
| `Corujas` | `A equipa Corujas saiu do torneio.` |
| `Lobos` | `A equipa Lobos tem partidas no torneio, e não pode sair. Nada mudou.` |

Confirma com o `torneio_equipa.py`: os Lobos continuam com o `lobo1` e o `zeca`.

Rever: [Uma operação com várias mudanças faz-se numa transação](../05-integracao-com-o-python.md#uma-operação-com-várias-mudanças-faz-se-numa-transação) e [Um erro da base chega ao utilizador como uma mensagem](../05-integracao-com-o-python.md#um-erro-da-base-chega-ao-utilizador-como-uma-mensagem).

### Exercício 11: Uma equipa nova com o primeiro jogador

O `torneio_inscricao.py` inscreve uma equipa nova. Uma equipa só entra no torneio com o seu primeiro jogador: ficam as duas coisas, ou nenhuma. O programa pergunta o nome da equipa, o nome no jogo do jogador e o nome verdadeiro dele.

Antes de mudar a base, o programa procura a equipa, e recusa-a se ela já existir. O programa não procura o nome no jogo: se já for de outro jogador, é a base que o recusa. Nos dois casos, nada muda na base:

| O utilizador escreve, por esta ordem | O programa mostra |
| --- | --- |
| `Dragões d'Ouro`, `draco` e `Duarte Alves` | `A equipa Dragões d'Ouro entrou no torneio, com o draco.` |
| `Lobos`, `lobinho` e `Luís Sá` | `Já há uma equipa chamada Lobos. Nada mudou.` |
| `Panteras`, `kiko` e `Kiko Nunes` | `Já há um jogador chamado kiko. A equipa Panteras não entrou no torneio.` |

No fim, o `torneio_resumo.py` mostra 5 equipas e 10 jogadores. Os Dragões d'Ouro estão na lista, e as Panteras não.

Rever: [A base diz o número da linha acabada de criar](../05-integracao-com-o-python.md#a-base-diz-o-número-da-linha-acabada-de-criar), [Uma operação com várias mudanças faz-se numa transação](../05-integracao-com-o-python.md#uma-operação-com-várias-mudanças-faz-se-numa-transação) e [Um erro da base chega ao utilizador como uma mensagem](../05-integracao-com-o-python.md#um-erro-da-base-chega-ao-utilizador-como-uma-mensagem).

<details>
<summary>Pista</summary>

O jogador precisa do número da equipa nova. O nome das equipas é `UNIQUE`, como o das espécies.

</details>

## Só os privilégios de que os programas precisam

### Exercício 12: Um utilizador que só lê

Os programas do torneio entram na base como `postgres`. Cria o utilizador `torneio_app`, com uma palavra-passe nova, e escreve o `torneio-privilegios.sql`, que lhe dá só o que o `torneio_resumo.py` usa. Corre-o no `psql` e passa o `torneio.env` para o `torneio_app`:

| Como `torneio_app` | Resultado esperado |
| --- | --- |
| `torneio_resumo.py` | A resposta que dava com o `postgres` |
| `torneio_calendario.py` | No fim do traceback, `permission denied for table partidas` |

Rever: [O utilizador da base só pode o que o programa precisa](../05-integracao-com-o-python.md#o-utilizador-da-base-só-pode-o-que-o-programa-precisa).

<details>
<summary>Pista</summary>

O `GRANT` só acrescenta. Se deste um privilégio a mais, tirá-lo do ficheiro não chega: reconstrói a base e corre o ficheiro outra vez.

</details>

### Exercício 13: Um utilizador para todos os programas

Completa o `torneio-privilegios.sql`, para o `torneio_app` poder correr todos os teus programas do torneio, e mais nada.

Reconstrói a base, com o `\i torneio.sql`, o `\i torneio-dados.sql` e o `\i torneio-privilegios.sql`, e corre os programas por esta ordem:

| Como `torneio_app` | Resultado esperado |
| --- | --- |
| `torneio_inscricao.py`, com `Dragões d'Ouro`, `draco` e `Duarte Alves` | `A equipa Dragões d'Ouro entrou no torneio, com o draco.` |
| `torneio_resumo.py` | `O torneio tem 6 equipas e 10 jogadores.`, e os seis nomes |
| `torneio_resultado.py`, com a partida `7`, `5`, `5` e `80` | `Resultado da partida 7 guardado: 5 a 5, em 80 minutos.` |
| `torneio_desistencia.py`, com `Corujas` | `A equipa Corujas saiu do torneio.` |
| no `psql`, aberto com `-U torneio_app`, `DELETE FROM partidas WHERE id = 1;` | `ERROR:  permission denied for table partidas` |
| no mesmo `psql`, `UPDATE equipas SET nome = 'Ursos' WHERE id = 1;` | `ERROR:  permission denied for table equipas` |
| `UPDATE jogadores SET nome_verdadeiro = 'Rui' WHERE id = 1;` | `ERROR:  permission denied for table jogadores` |
| `INSERT INTO partidas (data, equipa_casa_id, equipa_fora_id) VALUES ('2026-12-20', 1, 2);` | `ERROR:  permission denied for table partidas` |

Rever: [O utilizador da base só pode o que o programa precisa](../05-integracao-com-o-python.md#o-utilizador-da-base-só-pode-o-que-o-programa-precisa).

<details>
<summary>Pista</summary>

Faz primeiro a lista: que tabelas lê cada programa, em que tabelas acrescenta, muda ou apaga? Se o `torneio_resultado.py` dá `permission denied for table partidas`, mesmo com o `GRANT UPDATE`, revê no guia o que o `UPDATE` lê.

</details>

## Desafios

### Desafio 1: A partida que não existe

O `torneio_resultado.py` diz que guardou o resultado da partida 99, que não existe, e deixa mudar o resultado de uma partida que já se jogou. Faz o programa recusar as duas, com uma frase para cada uma, sem mudar nada na base. Experimenta com a 99 e com a 1. O `torneio_correcao.py` continua a funcionar. Rever: o [exemplo guiado](../05-integracao-com-o-python.md#as-funções-do-repositório).

### Desafio 2: A lista pela ordem que o utilizador escolhe

Muda o `torneio_equipa.py` para perguntar também a ordem da lista, pelo nome no jogo ou pelo nome verdadeiro. Uma ordem que não seja uma destas duas é recusada com uma frase. Com as Raposas, pelo nome verdadeiro, a lista começa no `kiko`, Francisco Lopes, e acaba na `fenix`, Marta Rocha. Rever: [Os nomes de tabelas e de colunas não são parâmetros](../05-integracao-com-o-python.md#os-nomes-de-tabelas-e-de-colunas-não-são-parâmetros).

## Critérios de conclusão

- O `torneio_repositorio.py` tem todo o SQL, e os programas não têm nenhum.
- Nenhum valor escrito pelo utilizador entra no texto de uma consulta.
- Em cada um dos exercícios 9, 10 e 11, as mudanças estão juntas num `ligacao.transaction()`.
- Com o servidor parado, os programas dos exercícios 6, 7 e 9 a 11 escrevem a frase do exercício 8, e não um traceback.
- O `torneio.env` está no `.gitignore`, e nenhuma palavra-passe está nos ficheiros `.py`.
- Os programas dão as respostas das tabelas, e as três linhas do exercício 5 estão no fim do `torneio_equipa.py`.
- O `torneio_app` tem só os privilégios que os programas usam.

![Rodapé](../../imagens/rodape.png)
