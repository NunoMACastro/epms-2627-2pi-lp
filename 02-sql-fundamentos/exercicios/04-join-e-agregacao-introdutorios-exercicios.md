![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: JOIN e agregação introdutórios

Praticas as junções de tabelas, com o `JOIN` e o `LEFT JOIN`, e os resumos, com as funções de agregação, o `GROUP BY` e o `HAVING`. Os exercícios 1 a 14 são obrigatórios. Trabalhas na base `torneio`, no servidor do laboratório, e guardas tudo no `torneio-relatorios.sql`, na pasta do projeto, cada consulta com o seu número num comentário, como `-- 1.2`. Para rever: o [guia do tema](../04-join-e-agregacao-introdutorios.md) e o [laboratório](../laboratorios/04-join-e-agregacao-introdutorios-laboratorio.md).

## O cenário

O torneio é o da [ficha do tema 03](03-dml-e-consultas-com-contexto-exercicios.md#o-cenário), com o `torneio.sql` e o `torneio-dados.sql` de lá. Inscreveu-se uma equipa nova, as Corujas, que ainda não tem jogadores, e as Raposas ganharam um terceiro jogador. No fim do teu `torneio-dados.sql`, acrescenta estas linhas:

```sql

-- Uma equipa nova, ainda sem jogadores, e mais um jogador nas Raposas.
INSERT INTO equipas (nome) VALUES
    ('Corujas');     -- 5

INSERT INTO jogadores (nome_no_jogo, nome_verdadeiro, equipa_id) VALUES
    ('fenix', 'Marta Rocha', 1);         -- 9
```

Entra na base `torneio` e reconstrói-a, com o `\i torneio.sql` e o `\i torneio-dados.sql`: o segundo acaba em `INSERT 0 1` e `INSERT 0 1`, as linhas novas. O torneio fica com cinco equipas, nove jogadores e sete partidas, três delas por jogar. Os resultados esperados são os desta base acabada de construir.

## Juntar tabelas

### Exercício 1: Equipas e jogadores

| Pergunta | Resultado esperado |
| --- | --- |
| 1. Em que equipa joga cada jogador? Mostra o nome no jogo e o nome da equipa. | 9 linhas, uma por jogador: o `ritaxx` com os Tubarões, o `kiko` com as Raposas |
| 2. A mesma lista, por ordem alfabética da equipa e, dentro de cada equipa, do nome no jogo. | 9 linhas, a começar na `nina` e no `sombra`, das Águias, e a acabar no `rexy` e no `ritaxx`, dos Tubarões |
| 3. Que equipa joga em casa em cada partida? Mostra o número da partida, a data e o nome da equipa. | 7 linhas: a partida 5 com os Tubarões, a 6 com as Raposas, a 7 com as Águias |

Rever: [O JOIN junta as linhas de duas tabelas](../04-join-e-agregacao-introdutorios.md#o-join-junta-as-linhas-de-duas-tabelas) e [Os nomes das colunas dizem de que tabela vêm](../04-join-e-agregacao-introdutorios.md#os-nomes-das-colunas-dizem-de-que-tabela-vêm).

### Exercício 2: Escolher pelo nome da equipa

Nestas perguntas, a consulta escolhe a equipa pelo nome, e não pelo número.

| Pergunta | Resultado esperado |
| --- | --- |
| 1. Que jogadores jogam nos Lobos? Mostra o nome no jogo e o nome verdadeiro. | 2 linhas: o `lobo1`, Leo Brás, e o `zeca`, José Costa |
| 2. Que jogadores não são das Raposas? Mostra o nome no jogo e o nome da equipa. | 6 linhas: todos menos o `kiko`, o `raio` e a `fenix` |
| 3. Que partidas jogam os Tubarões em casa? Mostra a data e os pontos, da mais antiga para a mais recente. | 2 linhas, por esta ordem: 6 de dezembro, 11 a 3, e 12 de dezembro, sem pontos |

Rever: [O JOIN com o WHERE e o ORDER BY](../04-join-e-agregacao-introdutorios.md#o-join-com-o-where-e-o-order-by).

### Exercício 3: Três tabelas

| Pergunta | Resultado esperado |
| --- | --- |
| 1. Que partidas em casa tem a equipa do `ritaxx`? Mostra o nome no jogo, o nome da equipa e a data. | 2 linhas: o `ritaxx`, dos Tubarões, a 6 e a 12 de dezembro |
| 2. Que jogadores têm jogo em casa a 13 de dezembro? Mostra o nome no jogo e o nome da equipa. | 5 linhas: o `kiko`, o `raio` e a `fenix`, das Raposas, e o `sombra` e a `nina`, das Águias |

Rever: [Três tabelas numa consulta](../04-join-e-agregacao-introdutorios.md#três-tabelas-numa-consulta) e [O JOIN com o WHERE e o ORDER BY](../04-join-e-agregacao-introdutorios.md#o-join-com-o-where-e-o-order-by).

<details>
<summary>Pista</summary>

Os jogadores e as partidas não apontam uns para os outros. Que tabela têm os dois em comum?

</details>

### Exercício 4: A equipa da casa e a de fora

| Pergunta | Resultado esperado |
| --- | --- |
| 1. A lista das partidas, por data, com o nome da equipa da casa, o nome da equipa de fora e os pontos de cada uma. Na mesma data, o número da partida desempata. | 7 linhas, por esta ordem: as partidas 1, 3, 4, 5, 2, 6 e 7. A primeira é Raposas contra Tubarões, 13 a 9, e a última Águias contra Tubarões, sem pontos |
| 2. Que partidas jogam os Lobos fora de casa? Mostra a data e o nome das duas equipas. | 2 linhas: Tubarões contra Lobos, a 6 de dezembro, e Raposas contra Lobos, a 13 |

Rever: [A mesma tabela duas vezes](../04-join-e-agregacao-introdutorios.md#a-mesma-tabela-duas-vezes).

## As linhas sem par

### Exercício 5: As equipas sem jogadores

| Pergunta | Resultado esperado |
| --- | --- |
| 1. Todas as equipas, com o nome no jogo de cada jogador. Uma equipa sem jogadores também aparece. | 10 linhas: as 9 do exercício 1 e mais uma, a das Corujas, sem jogador |
| 2. Que equipas ainda não têm nenhum jogador? | 1 linha: as Corujas |

Rever: [O JOIN deixa de fora as linhas sem par](../04-join-e-agregacao-introdutorios.md#o-join-deixa-de-fora-as-linhas-sem-par) e [O LEFT JOIN guarda as linhas da esquerda](../04-join-e-agregacao-introdutorios.md#o-left-join-guarda-as-linhas-da-esquerda).

<details>
<summary>Pista</summary>

Se a pergunta 2 te dá `(0 rows)`, corre a junção sem o `WHERE` e procura a linha das Corujas.

</details>

## Contar e resumir

### Exercício 6: Contas com uma tabela

| Pergunta | Resultado esperado |
| --- | --- |
| 1. Quantos jogadores há? | 9 |
| 2. Quanto durou a partida mais curta, e quanto durou a mais longa? | 45 e 90 |
| 3. Quantos minutos se jogaram ao todo? | 265 |
| 4. Quanto durou, em média, uma partida das que já se jogaram? | 66.25, com vários zeros a seguir |

Rever: [As funções de agregação resumem uma coluna](../04-join-e-agregacao-introdutorios.md#as-funções-de-agregação-resumem-uma-coluna).

### Exercício 7: O resumo das partidas

Escreve uma consulta que dê, numa só linha, quatro colunas:

- quantas partidas há;
- quantas já se jogaram;
- quanto duraram em média as que se jogaram, com uma casa decimal;
- quanto durou a mais longa.

| Resultado esperado |
| --- |
| 1 linha: 7 partidas, 4 jogadas, 66.3 minutos de média e 90 minutos a mais longa |

Rever: [As funções de agregação resumem uma coluna](../04-join-e-agregacao-introdutorios.md#as-funções-de-agregação-resumem-uma-coluna).

### Exercício 8: Um resumo por grupo

Estas perguntas fazem-se com uma só tabela, sem `JOIN`.

| Pergunta | Resultado esperado |
| --- | --- |
| 1. Quantas partidas há em cada data, por ordem de data? | 4 linhas: 5 de dezembro com 2, 6 com 2, 12 com 1 e 13 com 2 |
| 2. Quantos jogadores tem cada equipa? Mostra o número da equipa. | 4 linhas: a equipa 1 com 3, e as equipas 2, 3 e 4 com 2 |
| 3. Quantos minutos se jogaram em cada data, por ordem de data? | 4 linhas: 5 de dezembro com 150, 6 com 115, e 12 e 13 sem valor |

Rever: [O GROUP BY faz um resumo por grupo](../04-join-e-agregacao-introdutorios.md#o-group-by-faz-um-resumo-por-grupo).

### Exercício 9: O nome no lugar do número

Quantos jogadores tem cada equipa? A resposta mostra o nome da equipa, e as equipas sem jogadores ficam de fora.

| Resultado esperado |
| --- |
| 4 linhas: as Raposas com 3, e os Tubarões, os Lobos e as Águias com 2 |

Rever: [O GROUP BY faz um resumo por grupo](../04-join-e-agregacao-introdutorios.md#o-group-by-faz-um-resumo-por-grupo).

### Exercício 10: Os jogadores de cada equipa

Quantos jogadores tem cada equipa, incluindo as que não têm nenhum? E que nome no jogo vem primeiro, por ordem alfabética, em cada uma? A lista vai da equipa com mais jogadores para a equipa com menos, e o nome da equipa desempata.

| Resultado esperado |
| --- |
| 5 linhas, por esta ordem: as Raposas com 3 e a `fenix`; as Águias com 2 e a `nina`; os Lobos com 2 e o `lobo1`; os Tubarões com 2 e o `rexy`; as Corujas com 0 e sem nome |

Rever: [O LEFT JOIN guarda as linhas da esquerda](../04-join-e-agregacao-introdutorios.md#o-left-join-guarda-as-linhas-da-esquerda) e [Exemplo guiado](../04-join-e-agregacao-introdutorios.md#exemplo-guiado-os-pokémon-de-cada-treinador-com-o-gary). Para o nome que vem primeiro: [As funções de agregação resumem uma coluna](../04-join-e-agregacao-introdutorios.md#as-funções-de-agregação-resumem-uma-coluna).

<details>
<summary>Pista</summary>

Se as Corujas aparecem com 1, a contagem está a contar as linhas, e não os jogadores.

</details>

### Exercício 11: Escolher os grupos

| Pergunta | Resultado esperado |
| --- | --- |
| 1. Em que datas há duas partidas ou mais? | 3 linhas: 5, 6 e 13 de dezembro |
| 2. Que equipas têm mais de dois jogadores, e quantos tem cada uma? Mostra o nome da equipa. | 1 linha: as Raposas, com 3 |

Rever: [O HAVING escolhe os grupos](../04-join-e-agregacao-introdutorios.md#o-having-escolhe-os-grupos).

### Exercício 12: Escolher as palavras certas

Cada pergunta junta duas ou três coisas dos exercícios anteriores, e és tu que decides quais.

| Pergunta | Resultado esperado |
| --- | --- |
| 1. Que partidas acabaram empatadas? Mostra o nome das duas equipas. | 1 linha: Lobos e Águias |
| 2. Em que datas se jogaram mais de 100 minutos ao todo? | 2 linhas: 5 e 6 de dezembro |
| 3. Em que datas houve pelo menos duas partidas com mais de 50 minutos? | 1 linha: 5 de dezembro |

Rever: [A mesma tabela duas vezes](../04-join-e-agregacao-introdutorios.md#a-mesma-tabela-duas-vezes), [O GROUP BY faz um resumo por grupo](../04-join-e-agregacao-introdutorios.md#o-group-by-faz-um-resumo-por-grupo) e [O HAVING escolhe os grupos](../04-join-e-agregacao-introdutorios.md#o-having-escolhe-os-grupos).

<details>
<summary>Pista</summary>

Na pergunta 3, uma parte escolhe partidas, uma a uma, e a outra escolhe datas.

</details>

### Exercício 13: Contar sem repetir

| Pergunta | Resultado esperado |
| --- | --- |
| 1. De quantas equipas diferentes são os jogadores? Responde só com a tabela dos jogadores. | 4 |
| 2. Para cada equipa, quantos jogadores tem, e quantas partidas joga fora de casa? Responde com uma só consulta, com todas as equipas. | 5 linhas: as Raposas com 3 e 2, os Tubarões com 2 e 2, os Lobos com 2 e 2, as Águias com 2 e 1, e as Corujas com 0 e 0 |

Rever: [Uma junção a mais pode multiplicar as contagens](../04-join-e-agregacao-introdutorios.md#uma-junção-a-mais-pode-multiplicar-as-contagens).

### Exercício 14: As Corujas desapareceram

Um colega quer o número de partidas em casa que cada equipa já jogou, e escreveu esta consulta:

```sql
SELECT e.nome, COUNT(p.id) AS num_jogadas
FROM equipas AS e
LEFT JOIN partidas AS p ON p.equipa_casa_id = e.id
WHERE p.pontos_casa IS NOT NULL
GROUP BY e.id, e.nome
ORDER BY e.id;
```

A consulta corre sem erros, mas as Corujas não aparecem. Corrige-a, para dar este resultado:

| Resultado esperado |
| --- |
| 5 linhas: as Raposas, os Tubarões, os Lobos e as Águias com 1, e as Corujas com 0 |

Por baixo da consulta certa, escreve três linhas sobre o erro do colega:

```sql
-- Caso: o que devia aparecer e o que apareceu.
-- Causa: porque é que acontece.
-- Mudei: a linha, antes e depois.
```

Rever: [O LEFT JOIN guarda as linhas da esquerda](../04-join-e-agregacao-introdutorios.md#o-left-join-guarda-as-linhas-da-esquerda) e [As funções de agregação resumem uma coluna](../04-join-e-agregacao-introdutorios.md#as-funções-de-agregação-resumem-uma-coluna).

<details>
<summary>Pista</summary>

Corre a junção do colega sem o `WHERE` nem o `GROUP BY`, com o `e.nome` e o `p.pontos_casa`, e procura a linha das Corujas.

</details>

## Desafios

### Desafio 1: Os colegas do raio

Quem são os colegas de equipa do `raio`? Responde com uma só consulta, sem escreveres o nome nem o número da equipa. A resposta tem duas linhas, o `kiko` e a `fenix`. Rever: [A mesma tabela duas vezes](../04-join-e-agregacao-introdutorios.md#a-mesma-tabela-duas-vezes).

### Desafio 2: Os pontos marcados em casa

Quantos pontos marcou cada equipa nas partidas que jogou em casa? As partidas por jogar não têm pontos. Com o `JOIN`, a resposta dá as Raposas com 13, os Tubarões com 11, os Lobos com 7 e as Águias com 4, e as Corujas não aparecem. Explica num comentário porquê, e o que aparece na linha delas com o `LEFT JOIN`.

## Critérios de conclusão

- O `torneio-relatorios.sql` tem as consultas dos exercícios 1 a 14, cada uma com o seu número, e as três linhas do exercício 14.
- Numa base acabada de construir pelo `torneio.sql` e pelo `torneio-dados.sql`, com as linhas novas do cenário, as consultas dão os resultados das tabelas.

![Rodapé](../../imagens/rodape.png)
