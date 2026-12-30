![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: DDL e integridade

Praticas a criação das tabelas de um problema, o `INSERT` das linhas e as regras que a base faz cumprir. Os exercícios 1 a 13 são obrigatórios. Trabalhas no servidor do laboratório, numa base nova. As tabelas ficam no `torneio.sql`, os dados no `torneio-dados.sql` e as respostas por palavras em comentários no `torneio-respostas.sql`, na pasta do projeto. Para rever: o [guia do tema](../02-ddl-e-integridade.md) e o [laboratório](../laboratorios/02-ddl-e-integridade-laboratorio.md).

## O cenário

A escola vai guardar o torneio de um jogo de equipas numa base de dados, a base `torneio`. O modelo das tabelas já está decidido:

```text
equipas (id PK, nome)
jogadores (id PK, nome_no_jogo, nome_verdadeiro, equipa_id FK -> equipas)
partidas (id PK, data, equipa_casa_id FK -> equipas, equipa_fora_id FK -> equipas, pontos_casa NULL, pontos_fora NULL)
```

As regras do torneio são estas:

- Cada equipa tem um nome, com 30 caracteres no máximo, que não se repete.
- Cada jogador tem o nome com que joga, com 20 caracteres no máximo, que é único no torneio, e o nome verdadeiro, com 50 no máximo. Cada jogador joga numa equipa que existe.
- Cada partida tem uma data e duas equipas que existem, a da casa e a de fora, e uma equipa não joga contra si própria. Quando a partida acaba, guardam-se os pontos de cada equipa, que nunca são negativos. Uma partida marcada ainda não tem pontos.
- Todas as colunas são obrigatórias. Só os pontos de uma partida ficam sem valor, até ela acabar.
- A base dá os números das linhas.

Um exemplo de dados:

- as equipas Raposas e Tubarões;
- a jogadora Rita Matos, que joga como `ritaxx`, nos Tubarões;
- a partida de 5 de dezembro de 2026, Raposas contra Tubarões, que acabou 13 a 9;
- a partida de 12 de dezembro de 2026, Tubarões contra Raposas, ainda por jogar.

## Criar a base e as tabelas

### Exercício 1: A base e a primeira tabela

Cria a base `torneio`, no mesmo servidor da `ginasio`, e entra nela. No `torneio.sql`, escreve a tabela das equipas, só com duas colunas: o `id`, dado pela base, e o nome, obrigatório. No `torneio-dados.sql`, escreve o `INSERT` das duas equipas do exemplo. Corre os dois ficheiros.

O resultado esperado do `SELECT * FROM equipas;`:

```text
 id |   nome
----+----------
  1 | Raposas
  2 | Tubarões
(2 rows)
```

Rever: [Uma base de dados nova começa vazia](../02-ddl-e-integridade.md#uma-base-de-dados-nova-começa-vazia), [O INSERT acrescenta linhas](../02-ddl-e-integridade.md#o-insert-acrescenta-linhas) e [A base pode dar o número da chave primária](../02-ddl-e-integridade.md#a-base-pode-dar-o-número-da-chave-primária).

### Exercício 2: Correr outra vez

Muda o `torneio.sql` para poder correr as vezes que quiseres.

Casos de teste:

1. Corre o `torneio.sql` e o `torneio-dados.sql` duas vezes seguidas. Não aparece nenhum `ERROR`, e o `SELECT` do exercício 1 continua a dar as mesmas duas linhas, com os números 1 e 2.
2. Apaga a tabela à mão, com `DROP TABLE equipas;`, e corre os dois outra vez. O resultado é o mesmo, também sem nenhum `ERROR`.

Rever: [Um ficheiro que se volta a correr começa por apagar](../02-ddl-e-integridade.md#um-ficheiro-que-se-volta-a-correr-começa-por-apagar).

## As regras que a base garante

### Exercício 3: O nome que não se repete

Falta uma regra do cenário na tabela das equipas. Junta-a ao `torneio.sql` e reconstrói a base com os dois ficheiros. Depois, escreve no `psql` um `INSERT` para cada linha desta tabela, pela ordem:

| Equipa que tentas acrescentar | Resultado |
| --- | --- |
| Raposas | Recusada |
| Lobos | Aceite |
| Uma equipa com o nome a NULL | Recusada |

Rever: [O UNIQUE recusa os repetidos](../02-ddl-e-integridade.md#o-unique-recusa-os-repetidos).

### Exercício 4: A equipa de cada jogador

Acrescenta ao `torneio.sql` a tabela dos jogadores, por agora só com o `id`, o nome no jogo e a equipa, que tem de existir. Corre os dois ficheiros e escreve no `psql` um `INSERT` para cada linha desta tabela:

| Nome no jogo | Equipa | Resultado |
| --- | --- | --- |
| `ritaxx` | Tubarões | Aceite |
| `zeca` | a equipa com o número 5 | Recusado |

Rever: [A chave estrangeira recusa o que não existe](../02-ddl-e-integridade.md#a-chave-estrangeira-recusa-o-que-não-existe) e [A ordem das tabelas segue as chaves estrangeiras](../02-ddl-e-integridade.md#a-ordem-das-tabelas-segue-as-chaves-estrangeiras).

<details>
<summary>Pista</summary>

Se voltares a correr o `torneio.sql` e a base não deixar apagar as equipas, olha para a ordem dos `DROP`. As equipas já têm uma tabela a apontar para elas.

</details>

### Exercício 5: Os jogadores

A tabela dos jogadores ainda não tem tudo o que o cenário pede. Completa-a no `torneio.sql`, e acrescenta a Rita Matos ao `torneio-dados.sql`. Corre os dois ficheiros duas vezes seguidas, sem erros. Depois, escreve no `psql` um `INSERT` para cada linha desta tabela, pela ordem:

| Nome no jogo | Nome verdadeiro | Equipa | Resultado |
| --- | --- | --- | --- |
| `ritaxx` | Rita Almeida | Raposas | Recusado |
| `kiko` | Rita Matos | Tubarões | Aceite |
| `zeca` | José Costa | a equipa com o número 5 | Recusado |
| `raio` | Inês Faria | nenhuma | Recusado |

Rever: [O UNIQUE recusa os repetidos](../02-ddl-e-integridade.md#o-unique-recusa-os-repetidos) e [A ordem das tabelas segue as chaves estrangeiras](../02-ddl-e-integridade.md#a-ordem-das-tabelas-segue-as-chaves-estrangeiras).

### Exercício 6: As skins

O jogo do torneio tem skins, e a mesma skin pode existir em várias cores. Acrescenta ao `torneio.sql` a tabela `skins`, com o nome da skin e a cor, com 20 caracteres no máximo cada um. A mesma skin não aparece duas vezes na mesma cor.

Escreve no `psql` um `INSERT` para cada linha desta tabela, pela ordem:

| Skin | Cor | Resultado |
| --- | --- | --- |
| `Fantasma` | `azul` | Aceite |
| `Fantasma` | `verde` | Aceite |
| `Ninja` | `azul` | Aceite |
| `Fantasma` | `azul` | Recusada |

Rever: [O UNIQUE recusa os repetidos](../02-ddl-e-integridade.md#o-unique-recusa-os-repetidos).

### Exercício 7: O preço das skins

Cada skin tem também um preço, em moedas do jogo, que nunca é negativo. Junta-o à tabela das skins, no `torneio.sql`, e reconstrói a base. Uma skin a `0` moedas é aceite, e uma a `-1` é recusada.

Rever: [O CHECK recusa os valores fora da regra](../02-ddl-e-integridade.md#o-check-recusa-os-valores-fora-da-regra).

### Exercício 8: As mesas do colega

O torneio joga-se em mesas, espalhadas por várias salas. Em cada sala, os números das mesas começam no 1. A sala B12 e a sala C03 têm ambas uma mesa 1, mas nenhuma sala tem duas mesas com o mesmo número. Um colega escreveu esta tabela:

```sql
CREATE TABLE mesas (
    id INTEGER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
    sala VARCHAR(10) NOT NULL UNIQUE,
    numero INTEGER NOT NULL UNIQUE
);
```

O `CREATE TABLE` corre sem erros, mas destas três mesas só entra a primeira:

```sql
INSERT INTO mesas (sala, numero) VALUES ('B12', 1);
INSERT INTO mesas (sala, numero) VALUES ('B12', 2);
INSERT INTO mesas (sala, numero) VALUES ('C03', 1);
```

Copia a tabela para o teu `torneio.sql`, com o `DROP` dela, e corrige-a. Os três `INSERT` passam a entrar, e um segundo `INSERT` da mesa 1 da B12 é recusado. Junta-lhe também a regra que falta: nenhuma mesa tem um número abaixo de 1, e a mesa 0 da C03 é recusada. Guarda os três `INSERT` no `torneio-dados.sql`. No `torneio-respostas.sql`, escreve o relatório do erro:

```sql
-- Caso: o que devia acontecer e o que aconteceu.
-- Causa: porque é que acontece.
-- Mudei: as linhas, antes e depois.
```

Rever: [O UNIQUE recusa os repetidos](../02-ddl-e-integridade.md#o-unique-recusa-os-repetidos) e [O CHECK recusa os valores fora da regra](../02-ddl-e-integridade.md#o-check-recusa-os-valores-fora-da-regra).

### Exercício 9: As partidas

Acrescenta a tabela das partidas ao `torneio.sql`, e as duas partidas do exemplo ao `torneio-dados.sql`. Corre os dois ficheiros: no `SELECT * FROM partidas;` aparecem as duas, e a de 12 de dezembro sem pontos. Depois, escreve no `psql` um `INSERT` para cada linha desta tabela:

| Data | Casa | Fora | Pontos | Resultado |
| --- | --- | --- | --- | --- |
| 19 de dezembro | Raposas | Raposas | por jogar | Recusada |
| 19 de dezembro | Raposas | Tubarões | -3 a 10 | Recusada |
| 19 de dezembro | Raposas | Tubarões | 10 a -3 | Recusada |
| 19 de dezembro | Raposas | Tubarões | 0 a 0 | Aceite |
| 20 de dezembro | Raposas | a equipa com o número 5 | por jogar | Recusada |
| 20 de dezembro | a equipa com o número 5 | Raposas | por jogar | Recusada |
| 20 de dezembro | Raposas | nenhuma | por jogar | Recusada |
| sem data | Raposas | Tubarões | por jogar | Recusada |

Rever: [O CHECK recusa os valores fora da regra](../02-ddl-e-integridade.md#o-check-recusa-os-valores-fora-da-regra).

<details>
<summary>Pista</summary>

Uma das regras compara duas colunas da mesma linha, como a do início e do fim de um torneio, no guia.

</details>

### Exercício 10: Aceite ou recusado

Prevê o que a base faz a cada um destes seis `INSERT`, que correm um a seguir ao outro, na base acabada de construir pelos teus dois ficheiros:

```sql
INSERT INTO jogadores (nome_no_jogo, nome_verdadeiro, equipa_id) VALUES ('lobo1', 'Leo Brás', 3);
INSERT INTO equipas (nome) VALUES ('Lobos');
INSERT INTO jogadores (nome_no_jogo, nome_verdadeiro, equipa_id) VALUES ('lobo1', 'Leo Brás', 3);
INSERT INTO jogadores (nome_no_jogo, nome_verdadeiro, equipa_id) VALUES ('lobo2', NULL, 3);
INSERT INTO partidas (data, equipa_casa_id, equipa_fora_id, pontos_casa, pontos_fora) VALUES ('2026-12-20', 2, 3, 0, 0);
INSERT INTO partidas (data, equipa_casa_id, equipa_fora_id) VALUES ('2026-12-21', 3, 3);
```

Escreve as seis previsões no `torneio-respostas.sql`, antes de correres: aceite ou recusado e, se for recusado, que regra do cenário o recusa. Depois, corre-os e confirma. Quando a base não faz o que previste, relê a regra do cenário, para saberes se o erro está na previsão ou no `torneio.sql`.

Rever: [Prever o que a base aceita](../02-ddl-e-integridade.md#prever-o-que-a-base-aceita).

## Mudar uma tabela que já tem dados

### Exercício 11: Os computadores de cada mesa

A escola passa a guardar quantos computadores tem cada mesa, de 1 a 10. Quando ninguém diz quantos são, a mesa tem 2. Acrescenta a coluna `computadores` à tabela das mesas, sem apagar as mesas que lá estão, e escreve no `torneio-respostas.sql`, em comentário, o comando que usaste. Depois, junta a coluna ao `torneio.sql`.

Casos de teste, na base com as três mesas do exercício 8, antes de voltares a correr os ficheiros:

| Comando | Resultado |
| --- | --- |
| `SELECT * FROM mesas;` | As três mesas, com 2 computadores cada uma |
| O `INSERT` da mesa 2 da C03, sem dizer os computadores | Aceite, com 2 |
| O `INSERT` da mesa 3 da C03, com 10 computadores | Aceite, com 10 |
| O `INSERT` da mesa 4 da C03, com 1 computador | Aceite, com 1 |
| O `INSERT` da mesa 5 da C03, com 0 computadores | Recusado |
| O `INSERT` da mesa 5 da C03, com 11 computadores | Recusado |

Rever: [O ALTER TABLE muda uma tabela sem perder os dados](../02-ddl-e-integridade.md#o-alter-table-muda-uma-tabela-sem-perder-os-dados).

### Exercício 12: A duração das partidas

A escola passa a guardar a duração de cada partida, em minutos, de 1 a 90. A duração só se sabe quando a partida acaba. Acrescenta a coluna `duracao` às partidas, como fizeste às mesas: primeiro na base, com o comando em comentário no `torneio-respostas.sql`, e depois no `torneio.sql`.

Casos de teste, na base como estava, antes de voltares a correr os ficheiros, pela ordem:

| Comando | Resultado |
| --- | --- |
| `SELECT * FROM partidas;` | As partidas que já lá estavam aparecem sem duração |
| `INSERT INTO partidas (data, equipa_casa_id, equipa_fora_id, pontos_casa, pontos_fora, duracao) VALUES ('2026-12-26', 1, 2, 7, 7, 90);` | Aceite |
| `INSERT INTO partidas (data, equipa_casa_id, equipa_fora_id) VALUES ('2026-12-27', 2, 1);` | Aceite, sem duração |
| `INSERT INTO partidas (data, equipa_casa_id, equipa_fora_id, pontos_casa, pontos_fora, duracao) VALUES ('2026-12-28', 2, 1, 3, 4, 0);` | Recusado |
| `INSERT INTO partidas (data, equipa_casa_id, equipa_fora_id, pontos_casa, pontos_fora, duracao) VALUES ('2026-12-29', 1, 2, 5, 2, 95);` | Recusado |

Rever: [O ALTER TABLE muda uma tabela sem perder os dados](../02-ddl-e-integridade.md#o-alter-table-muda-uma-tabela-sem-perder-os-dados).

<details>
<summary>Pista</summary>

Que valor deve ter a coluna nova numa partida que ainda não acabou?

</details>

### Exercício 13: Os prémios, do princípio ao fim

O torneio tem prémios, e a tabela deles é toda tua. As regras são estas:

- Cada prémio tem um nome, com 40 caracteres no máximo, e é para um lugar da classificação, do 1 ao 3.
- Um lugar pode ter vários prémios, e o mesmo prémio pode dar-se em dois lugares. Mas no mesmo lugar, um prémio não aparece duas vezes.
- Cada prémio tem uma quantidade, que é pelo menos 1. Quando ninguém a diz, é 1.

Acrescenta a tabela `premios` ao `torneio.sql`, e estes três prémios ao `torneio-dados.sql`:

- o troféu do torneio, para o 1.º lugar, sem dizeres a quantidade;
- os auscultadores, para o 1.º lugar, com a quantidade 5;
- os auscultadores, para o 2.º lugar, também com a quantidade 5.

Corre os dois ficheiros: a tabela fica com três linhas, e o troféu com a quantidade 1. Depois, escreve no `torneio-respostas.sql` cinco `INSERT` que a base recuse, cada um com a regra em comentário:

- um prémio repetido no mesmo lugar, com outra quantidade;
- um lugar que não existe;
- uma quantidade errada;
- um prémio sem nome;
- um prémio sem lugar.

Corre-os, e confirma que a mensagem de cada um fala da regra que escreveste.

Rever: [De cada regra à restrição](../02-ddl-e-integridade.md#de-cada-regra-à-restrição) e [O ALTER TABLE muda uma tabela sem perder os dados](../02-ddl-e-integridade.md#o-alter-table-muda-uma-tabela-sem-perder-os-dados).

<details>
<summary>Pista</summary>

Todas as linhas de um `INSERT` preenchem as mesmas colunas. O troféu não diz a quantidade, e os auscultadores dizem.

</details>

## Desafios

### Desafio 1: A mesma partida duas vezes

A escola não quer a mesma partida marcada duas vezes: as mesmas duas equipas, na mesma data. Junta essa regra às partidas e confirma que um segundo `INSERT` da partida de 5 de dezembro, Raposas contra Tubarões, é recusado. Depois, experimenta a mesma data com as equipas trocadas, Tubarões contra Raposas. A tua regra apanha-a? Escreve porquê num comentário.

### Desafio 2: Raposas e raposas

A base já tem as Raposas. Corre `INSERT INTO equipas (nome) VALUES ('raposas');`: a base aceita-o ou recusa-o? Explica o resultado num comentário, e diz se isso pode ser um problema para o torneio.

## Critérios de conclusão

- O `torneio.sql` e o `torneio-dados.sql` correm as vezes que quiseres, sem erros, e criam as seis tabelas com as regras dos enunciados e as colunas dos exercícios 11 e 12.
- Os casos de teste dão os resultados das tabelas.
- No `\d` de cada tabela, os tamanhos dos textos são os do enunciado, e só os pontos e a duração de uma partida podem ficar sem valor.
- O `torneio-respostas.sql` tem o relatório do exercício 8, as seis previsões do 10, os comandos do 11 e do 12, e os cinco `INSERT` recusados do 13.

![Rodapé](../../imagens/rodape.png)
