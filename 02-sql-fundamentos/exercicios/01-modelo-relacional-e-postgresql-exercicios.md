![Cabeçalho](../../imagens/cabecalho.png)

# Ficha de exercícios: Modelo relacional e ambiente PostgreSQL

Praticas a leitura das tabelas, a escolha das colunas, os tipos de dados, o NULL, as chaves e o desenho das tabelas de um problema. Os exercícios 1 a 11 são obrigatórios. Os exercícios 1 a 7 fazem-se na base `pokemon` do laboratório, com o servidor a correr. Guarda tudo no `perguntas-tema-01.sql`, na pasta do projeto: as consultas, com o número de cada exercício, e as respostas por palavras em comentários. Os modelos dos exercícios 10 e 11 podem ficar lá ou no papel. Para rever: o [guia do tema](../01-modelo-relacional-e-postgresql.md) e o [laboratório](../laboratorios/01-modelo-relacional-e-postgresql-laboratorio.md).

## Perguntar à base dos Pokémon

### Exercício 1: Três listas

Escreve uma consulta para cada pedido:

| Pedido | Linhas | Colunas | A primeira linha |
| --- | ---: | ---: | --- |
| 1.1. O nome de cada espécie | 7 | 1 | `Charmander` |
| 1.2. A vida e o ataque de cada Pokémon | 6 | 2 | `90` e `40` |
| 1.3. Os tipos, com todas as colunas | 5 | 2 | `1` e `Fogo` |

Rever: [O SQL pergunta, e o SGBD responde](../01-modelo-relacional-e-postgresql.md#o-sql-pergunta-e-o-sgbd-responde) e [Escolher as colunas](../01-modelo-relacional-e-postgresql.md#escolher-as-colunas).

### Exercício 2: A lista dos combates

Queremos uma lista dos combates com o vencedor, a data e o líder de cada um, por esta ordem. A resposta tem 3 linhas e 3 colunas. A primeira linha é `2 | 2026-11-03 | 2`, e a segunda `1 | 2026-11-03 | 2`.

Rever: [Escolher as colunas](../01-modelo-relacional-e-postgresql.md#escolher-as-colunas).

### Exercício 3: Quatro consultas parecidas

Antes de as correres, diz se cada uma destas consultas dá uma resposta ou um erro:

```sql
SELECT nome, tipo_id FROM especies;
SELECT tipo_id nome FROM especies;
SELECT nome, tipo_id, FROM especies;
SELECT nome, tipo FROM especies;
```

- Se dá uma resposta: quantas linhas e quantas colunas tem, que nome tem cada coluna e o que está nela.
- Se dá um erro: em que passo para o servidor, ao ler o texto ou ao confirmar os nomes, e como corrigias a consulta.

Rever: [Escolher as colunas](../01-modelo-relacional-e-postgresql.md#escolher-as-colunas) e [O servidor decide como ir buscar os dados](../01-modelo-relacional-e-postgresql.md#o-servidor-decide-como-ir-buscar-os-dados).

### Exercício 4: Quatro vezes a mesma linha

Um colega queria a lista dos treinadores, com o nome e a cidade, e escreveu isto:

```sql
SELECT 'nome', 'cidade' FROM treinadores;
```

Não deu erro, mas a resposta tem quatro linhas iguais, e nenhum treinador. Corre a consulta, encontra a causa e escreve o relatório do erro:

```sql
-- Caso: o que devia aparecer e o que apareceu.
-- Causa: porque é que acontece.
-- Mudei: a consulta, antes e depois.
```

Rever: [Cada coluna tem um tipo de dados](../01-modelo-relacional-e-postgresql.md#cada-coluna-tem-um-tipo-de-dados).

### Exercício 5: Que tipo de dados

A base vai guardar mais quatro dados. Escolhe o tipo de dados de cada um, `INTEGER`, `VARCHAR` com um limite ou `DATE`, e diz porquê:

1. O peso de um Pokémon, em gramas.
2. O dia em que um Pokémon foi capturado.
3. O nome de um golpe, como `Choque do Trovão`.
4. O número de telemóvel de um treinador, que pode começar por `+351`.

Rever: [Cada coluna tem um tipo de dados](../01-modelo-relacional-e-postgresql.md#cada-coluna-tem-um-tipo-de-dados).

### Exercício 6: NULL, zero ou texto vazio

Para cada caso, diz que valor devia ficar na célula, NULL, `0`, `''` ou outro, e porquê. Depois, vê no `\d` da tabela se a base de dados o aceita. Se a base recusar o valor certo, não o troques por outro: diz o que mudavas na tabela.

1. A alcunha de um Pokémon a quem o treinador nunca deu alcunha.
2. O ataque de um Pokémon acabado de capturar, que ainda ninguém mediu.
3. A vida de um Pokémon que acabou de ficar KO.

Rever: [O NULL quer dizer que não há valor](../01-modelo-relacional-e-postgresql.md#o-null-quer-dizer-que-não-há-valor).

### Exercício 7: Seguir as chaves

Responde só com consultas `SELECT`, uma de cada vez, a procurar cada número na outra tabela.

1. Um só Pokémon tem a alcunha vazia, `''`. Qual é o tipo dele, como o Fogo ou a Planta?
2. No combate 1, quem venceu, e contra quem?

Rever: [A chave estrangeira aponta para outra tabela](../01-modelo-relacional-e-postgresql.md#a-chave-estrangeira-aponta-para-outra-tabela) e [O NULL quer dizer que não há valor](../01-modelo-relacional-e-postgresql.md#o-null-quer-dizer-que-não-há-valor).

<details>
<summary>Pista</summary>

Se vires mais do que uma alcunha em branco, o `psql` não te está a mostrar o NULL: usa o comando da fase 6 do laboratório. E para chegar ao tipo de um Pokémon capturado, há uma tabela pelo meio.

</details>

## Desenhar as tabelas de um problema

A escola organiza um torneio de um jogo de equipas, e quer guardá-lo numa base de dados. Estes dados servem aos exercícios 8, 9 e 11 e aos desafios:

- Cada equipa tem um nome.
- Cada jogador tem o nome com que joga, que é único no torneio, e o nome verdadeiro, e joga numa só equipa. Pode mudar o nome com que joga.
- Cada partida é entre duas equipas, numa data. Quando a partida acaba, guardam-se os pontos de cada equipa. Antes disso, a partida está marcada e ainda não tem pontos.

Um exemplo:

- as equipas Raposas e Tubarões;
- a jogadora Rita Matos, que joga como `ritaxx`, nos Tubarões;
- a partida de 5 de dezembro de 2026, Raposas contra Tubarões, que acabou 13 a 9;
- a partida de 12 de dezembro de 2026, Tubarões contra Raposas, ainda por jogar.

### Exercício 8: A chave primária dos jogadores

A tabela dos jogadores pode ter quatro colunas: um número, o nome com que joga, o nome verdadeiro e a equipa. Diz, para cada uma, se servia de chave primária e porquê. No fim, escolhe uma.

Rever: [A chave primária identifica cada linha](../01-modelo-relacional-e-postgresql.md#a-chave-primária-identifica-cada-linha).

### Exercício 9: De que lado fica a chave

Para cada par, faz a pergunta nos dois sentidos, diz em que tabela fica a chave estrangeira e dá um nome à coluna. Escreve as três respostas em comentários, uma linha por par. O primeiro está feito:

| Par | A pergunta, nos dois sentidos | A chave estrangeira |
| --- | --- | --- |
| Treinadores e Pokémon | Um treinador tem muitos Pokémon. Um Pokémon tem um só treinador. | `pokemons.treinador_id` |
| Equipas e jogadores | | |
| Canais e vídeos de um site de vídeos | | |
| Vídeos e comentários | | |

Rever: [O modelo desenha-se antes das tabelas](../01-modelo-relacional-e-postgresql.md#o-modelo-desenha-se-antes-das-tabelas).

### Exercício 10: Os canais e os vídeos

Desenha o modelo relacional de um site de vídeos, só com duas tabelas, os canais e os vídeos:

- Cada canal tem um nome e a data em que foi criado.
- Cada vídeo é de um canal, e tem um título, a duração em segundos e a data de publicação. Um rascunho ainda não tem data de publicação.

Escreve-o numa linha por tabela, como no guia, com a `PK`, a `FK` e a seta, e o `NULL` nas colunas que podem ficar sem valor. Diz também o tipo de dados de cada coluna.

O modelo tem de guardar este exemplo:

- o canal Ginásio do Ash, criado a 1 de março de 2024;
- o vídeo `Como capturar um Pikachu`, desse canal, com 620 segundos, publicado a 5 de março de 2024;
- o vídeo `Os melhores golpes`, do mesmo canal, com 415 segundos, ainda em rascunho.

Rever: [O modelo desenha-se antes das tabelas](../01-modelo-relacional-e-postgresql.md#o-modelo-desenha-se-antes-das-tabelas).

### Exercício 11: O modelo do torneio

Desenha o modelo relacional do torneio, com as tabelas e as colunas de cada uma. Marca a chave primária e as chaves estrangeiras de cada tabela, e as colunas que podem ficar sem valor. O modelo tem de conseguir guardar o exemplo do enunciado e mais uma partida, que as mesmas equipas jogaram a 19 de dezembro e acabou 6 a 10. Os 13 a 9 da primeira não se perdem.

Rever: [Exemplo guiado: o modelo do ginásio](../01-modelo-relacional-e-postgresql.md#exemplo-guiado-o-modelo-do-ginásio).

<details>
<summary>Pista</summary>

Começa pelas coisas do enunciado que têm dados próprios. Depois, para cada par de tabelas ligadas, pergunta nos dois sentidos quantos há de cada lado. Se uma tabela se liga duas vezes à mesma, vê o que o guia faz com os combates.

</details>

## Desafios

### Desafio 1: A tabela que repete tudo

Um colega guardou os vídeos do exercício 10 numa só tabela:

| titulo | duracao | canal | canal_criado_em |
| --- | ---: | --- | --- |
| Como capturar um Pikachu | 620 | Ginásio do Ash | 2024-03-01 |
| Os melhores golpes | 415 | Ginasio do Ash | 2024-03-02 |

Diz que problemas tem esta tabela e como os resolve o teu modelo do exercício 10.

### Desafio 2: O jogador que muda de equipa

A meio do torneio, um jogador muda de equipa, e queremos saber por que equipa jogou cada partida. O teu modelo do exercício 11 consegue guardá-lo? Se não consegue, o que lhe mudavas? Rever: o bloco "a relação de muitos para muitos", no fim da [Parte 3](../01-modelo-relacional-e-postgresql.md#parte-3-o-null-as-chaves-e-o-modelo) do guia.

## Critérios de conclusão

- As consultas dos exercícios 1, 2 e 7 correm na base `pokemon` e dão as respostas que o enunciado pede.
- As respostas dos exercícios 3 a 9 estão escritas, com o relatório do 4 em três linhas.
- Os dois modelos têm as tabelas, as colunas, as chaves primárias e as estrangeiras, e as colunas que podem ficar sem valor, e guardam os exemplos dos enunciados.

![Rodapé](../../imagens/rodape.png)
