![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Integração com o Python

Praticas os programas em Python que usam a base `torneio`, com o psycopg, os parâmetros, as transações e um utilizador só com o que precisa. Os exercícios 1 a 6 são obrigatórios. Os ficheiros ficam na pasta do projeto: todo o SQL no `torneio_repositorio.py`, um programa para cada um dos exercícios 1, 2, 3 e 5, e os privilégios no `torneio-privilegios.sql`. Para rever: o [guia do tema](../05-integracao-com-o-python.md) e o [laboratório](../laboratorios/05-integracao-com-o-python-laboratorio.md).

## O cenário

O torneio é o da [ficha do tema 04](04-join-e-agregacao-introdutorios-exercicios.md#o-cenário), com cinco equipas, nove jogadores e sete partidas, três delas por jogar. Antes de começares, reconstrói a base `torneio`, com o `\i torneio.sql` e o `\i torneio-dados.sql`.

Os programas do torneio não usam o `.env` do ginásio, que liga à base `ginasio`. Usam um ficheiro próprio, o `torneio.env`, na pasta do projeto, com estas linhas e a palavra-passe do `postgres` a seguir ao `PGPASSWORD=`:

```text
PGHOST=127.0.0.1
PGPORT=5433
PGDATABASE=torneio
PGUSER=postgres
PGPASSWORD=
```

O `torneio.env` tem uma palavra-passe e não vai para o Git: acrescenta uma linha `torneio.env` ao teu `.gitignore`. O `carregar_env` e o `ligar` do torneio são os do teu `repositorio.py`, copiados para o `torneio_repositorio.py`.

Os resultados esperados são os da base acabada de construir, com os exercícios feitos por ordem.

## Exercício 1: O resumo do torneio

Queremos um programa, o `torneio_resumo.py`, que diga quantas equipas e quantos jogadores há no torneio. A ligação lê o `torneio.env`, e as duas perguntas à base ficam no `torneio_repositorio.py`.

| O programa mostra |
| --- |
| `O torneio tem 5 equipas e 9 jogadores.` |

Rever: [O programa lê a ligação do .env](../05-integracao-com-o-python.md#o-programa-lê-a-ligação-do-env) e [O repositório guarda todo o SQL](../05-integracao-com-o-python.md#o-repositório-guarda-todo-o-sql).

<details>
<summary>Pista</summary>

Se aparece `relation "equipas" does not exist`, o programa está ligado à base `ginasio`. Confirma que ficheiro o `carregar_env` está a ler.

</details>

## Exercício 2: Os jogadores de uma equipa

Queremos um programa, o `torneio_equipa.py`, que pergunte o nome de uma equipa e mostre os jogadores dela. Cada jogador fica numa linha, com o nome no jogo e o nome verdadeiro, e a lista vai pela ordem do nome no jogo. Se a equipa não tiver jogadores, ou não existir, o programa diz `Nenhum jogador na equipa <nome>.`.

| O utilizador escreve | O programa mostra |
| --- | --- |
| `Águias` | `nina, Carolina Dias` e `sombra, Tiago Neves` |
| `Corujas` | `Nenhum jogador na equipa Corujas.` |
| `Lobos' OR '1'='1` | `Nenhum jogador na equipa Lobos' OR '1'='1.` |

Rever: [O %s passa o valor à parte](../05-integracao-com-o-python.md#o-s-passa-o-valor-à-parte).

## Exercício 3: O resultado de uma partida

Queremos um programa, o `torneio_resultado.py`, que guarde o resultado de uma partida que acabou. Pergunta o número da partida, os pontos da equipa da casa, os pontos da equipa de fora e a duração, em minutos, e escreve-os na partida.

| O utilizador escreve | O programa mostra |
| --- | --- |
| a partida `2`, `8` pontos, `11` pontos e `75` minutos | `Resultado da partida 2 guardado: 8 a 11, em 75 minutos.` |

Confirma no `psql` que a partida 2 ficou com os 8 pontos, os 11 pontos e os 75 minutos.

Rever: [O INSERT do Python precisa do commit](../05-integracao-com-o-python.md#o-insert-do-python-precisa-do-commit) e o `registar_vitoria`, em [Uma operação com várias mudanças faz-se numa transação](../05-integracao-com-o-python.md#uma-operação-com-várias-mudanças-faz-se-numa-transação).

## Exercício 4: As recusas do resultado

O `torneio_resultado.py` mostra um traceback quando a base recusa o resultado, ou quando o servidor está parado. Muda o programa para, nos dois casos, escrever uma frase e não mudar nada na base.

| O utilizador escreve | O programa mostra |
| --- | --- |
| a partida `6`, `10` pontos, `4` pontos e `95` minutos | `Os pontos não podem ser negativos, e a duração vai de 1 a 90 minutos. Nada mudou.` |
| a partida `6`, `-3` pontos, `4` pontos e `50` minutos | a mesma frase |
| a partida `6`, `10` pontos, `4` pontos e `50` minutos, com o servidor parado pelo `docker compose stop` | `Não foi possível ligar à base. Confirma o servidor e o ficheiro .env.` |

Depois das três, arranca o servidor outra vez, com `docker compose up -d`. A partida 6 continua sem pontos e sem duração.

Rever: [Um erro da base chega ao utilizador como uma mensagem](../05-integracao-com-o-python.md#um-erro-da-base-chega-ao-utilizador-como-uma-mensagem).

## Exercício 5: Uma equipa nova com o primeiro jogador

Queremos um programa, o `torneio_inscricao.py`, que inscreva uma equipa nova. Uma equipa só entra no torneio com o seu primeiro jogador: ficam as duas coisas, ou nenhuma. O programa pergunta o nome da equipa, o nome no jogo do jogador e o nome verdadeiro dele.

O programa recusa uma equipa que já existe, que procura antes de mudar a base. Recusa também um nome no jogo que outro jogador já tem, que só a base vê, pelo `UNIQUE` dos jogadores. Diz porquê numa frase, e, quando recusa, nada muda na base.

| O utilizador escreve, por esta ordem | O programa mostra |
| --- | --- |
| `Dragões d'Ouro`, `draco` e `Duarte Alves` | `A equipa Dragões d'Ouro entrou no torneio, com o draco.` |
| `Lobos`, `lobinho` e `Luís Sá` | `Já há uma equipa chamada Lobos. Nada mudou.` |
| `Panteras`, `kiko` e `Kiko Nunes` | `Já há um jogador chamado kiko. A equipa Panteras não entrou no torneio.` |

No fim, o torneio tem seis equipas, com os Dragões d'Ouro e sem as Panteras, e dez jogadores.

Rever: [Uma operação com várias mudanças faz-se numa transação](../05-integracao-com-o-python.md#uma-operação-com-várias-mudanças-faz-se-numa-transação) e o [exemplo guiado](../05-integracao-com-o-python.md#exemplo-guiado-uma-captura-pedida-ao-utilizador).

<details>
<summary>Pista</summary>

O jogador precisa do número da equipa nova, que a base só dá depois do `INSERT` da equipa. O `INSERT` não devolve linhas, mas, dentro da mesma transação, a equipa nova já existe para as consultas seguintes.

</details>

## Exercício 6: Um utilizador só para o torneio

Os programas do torneio entram na base como `postgres`. Cria o utilizador `torneio_app`, com uma palavra-passe nova, e escreve o `torneio-privilegios.sql`, que lhe dá só os privilégios que os programas dos exercícios 1 a 5 usam. Corre-o na base `torneio` como ela ficou no fim do exercício 5, sem a reconstruir, e passa o `torneio.env` para o `torneio_app`. Se a reconstruíres, corre outra vez o exercício 5 antes desta tabela.

| Como `torneio_app` | Resultado esperado |
| --- | --- |
| `python3 torneio_resumo.py` | `O torneio tem 6 equipas e 10 jogadores.` |
| `python3 torneio_equipa.py`, com `Dragões d'Ouro` | `draco, Duarte Alves` |
| `python3 torneio_resultado.py`, com a partida `7`, `5`, `5` e `80` | `Resultado da partida 7 guardado: 5 a 5, em 80 minutos.` |
| no `psql`, `DELETE FROM jogadores WHERE nome_no_jogo = 'draco';` | `ERROR:  permission denied for table jogadores` |

Rever: [O programa entra na base com um utilizador só com o que precisa](../05-integracao-com-o-python.md#o-programa-entra-na-base-com-um-utilizador-só-com-o-que-precisa).

<details>
<summary>Pista</summary>

Se o `torneio_resultado.py` dá `permission denied for table partidas`, mesmo com o `GRANT UPDATE`, revê no guia o que o `UPDATE` lê.

</details>

## Desafios

### Desafio 1: A partida que não existe

O `torneio_resultado.py` diz que guardou o resultado da partida 99, que não existe, e deixa mudar o resultado de uma partida que já se jogou. Faz o programa recusar as duas, com uma frase para cada uma, sem mudar nada na base. Rever: o [exemplo guiado](../05-integracao-com-o-python.md#as-funções-do-repositório).

### Desafio 2: A lista pela ordem que o utilizador escolhe

Muda o `torneio_equipa.py` para perguntar também a ordem da lista, pelo nome no jogo ou pelo nome verdadeiro. Uma ordem que não seja uma destas duas é recusada com uma frase. Com as Raposas, pelo nome verdadeiro, a lista começa no `kiko`, Francisco Lopes, e acaba na `fenix`, Marta Rocha. Rever: [Os nomes de tabelas e de colunas não são parâmetros](../05-integracao-com-o-python.md#os-nomes-de-tabelas-e-de-colunas-não-são-parâmetros).

## Critérios de conclusão

- O `torneio_repositorio.py` tem todo o SQL, e os quatro programas não têm nenhum.
- Nenhum valor escrito pelo utilizador entra no texto de uma consulta.
- O `torneio.env` está no `.gitignore`, e nenhuma palavra-passe está nos ficheiros `.py`.
- Numa base acabada de construir, com o `torneio-privilegios.sql` a correr depois dos dados, os programas, como `torneio_app`, dão os resultados das tabelas, pela ordem dos exercícios.

![Rodapé](../../imagens/rodape.png)
