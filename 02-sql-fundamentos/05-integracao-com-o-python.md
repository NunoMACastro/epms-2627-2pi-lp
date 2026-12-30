![Cabeçalho](../imagens/cabecalho.png)

# Integração com o Python

Até aqui, fizeste as perguntas à base `ginasio` no `psql`, à mão. Neste guia, é um programa em Python que as faz, e que usa as respostas. O programa liga-se à base sem ter a palavra-passe no código, passa os valores das consultas à parte e muda os dados numa transação. E entra na base com um utilizador próprio, que só pode fazer o que o programa precisa.

Usa, do tema 04, o `JOIN`, e, do tema 03, as transações. Do Python, as exceções e os módulos. Rever, do tema 04: [O JOIN junta as linhas de duas tabelas](04-join-e-agregacao-introdutorios.md#o-join-junta-as-linhas-de-duas-tabelas). Do tema 03: [Uma transação deixa desfazer as mudanças](03-dml-e-consultas-com-contexto.md#uma-transação-deixa-desfazer-as-mudanças). Do Python: [Apanhar a recusa: try, except e else](../01-python-avancado/04-excecoes-depuracao-e-logging.md#apanhar-a-recusa-try-except-e-else). Para praticar: [laboratório](laboratorios/05-integracao-com-o-python-laboratorio.md) e [ficha de exercícios](exercicios/05-integracao-com-o-python-exercicios.md).

## Neste guia

1. [Parte 1: Do Python à base de dados](#parte-1-do-python-à-base-de-dados)
2. [Parte 2: Os valores entram como parâmetros](#parte-2-os-valores-entram-como-parâmetros)
3. [Parte 3: Mudar dados a partir do Python](#parte-3-mudar-dados-a-partir-do-python)
4. [Parte 4: Só os privilégios de que o programa precisa](#parte-4-só-os-privilégios-de-que-o-programa-precisa)
5. [Exemplo guiado: uma captura pedida ao utilizador](#exemplo-guiado-uma-captura-pedida-ao-utilizador)

## Parte 1: Do Python à base de dados

### O programa lê a ligação do .env

Para se ligar à base, o programa tem de saber onde ela está e com que utilizador entra. São cinco valores: o endereço do servidor, a porta, o nome da base, o utilizador e a palavra-passe. Se a palavra-passe estiver escrita no código, vai para o Git com ele, e quem vir o ficheiro fica a conhecê-la.

A palavra-passe do servidor já vive no `.env`, desde o tema 01, e o `.gitignore` deixa-o fora do Git. As linhas da ligação do programa juntam-se a ele, com os nomes que o psycopg procura:

```text
POSTGRES_PASSWORD=a-palavra-passe-do-servidor
PGHOST=127.0.0.1
PGPORT=5433
PGDATABASE=ginasio
PGUSER=postgres
PGPASSWORD=a-palavra-passe-do-servidor
```

São **variáveis de ambiente**: valores com um nome que um programa recebe de fora, sem estarem no código. O `PGHOST` é o endereço, o `PGPORT` a porta, o `PGDATABASE` a base, o `PGUSER` o utilizador e o `PGPASSWORD` a palavra-passe. O endereço, a porta, o utilizador e a palavra-passe são os que escreveste no pgAdmin, no laboratório do tema 01.

O Python guarda as variáveis de ambiente num dicionário, o `os.environ`, do módulo `os`. Uma função pequena lê o `.env`, linha a linha, e põe cada variável nesse dicionário:

```python
import os


def carregar_env(caminho=".env"):
    """Lê o ficheiro .env e põe cada variável no ambiente do programa."""
    with open(caminho, encoding="utf-8") as ficheiro:
        for linha in ficheiro:
            linha = linha.strip()
            if not linha or linha.startswith("#"):
                continue
            # O split com o 1 parte só no primeiro =, e uma palavra-passe
            # com um = no meio fica inteira.
            nome, valor = linha.split("=", 1)
            os.environ[nome] = valor
```

É o `with open` do 10.º ano. Cada linha `NOME=valor` passa a ser o par `os.environ["NOME"] = "valor"`. Quatro linhas, uma a uma:

| Linha do `.env` | O que a função faz | O que fica no `os.environ` |
| --- | --- | --- |
| `# A ligação à base` | salta-a, porque é um comentário | nada |
| `PGPORT=5433` | divide-a no `=` | `PGPORT`, com o texto `"5433"` |
| `PGPASSWORD=ab=cd` | divide-a só no primeiro `=` | `PGPASSWORD`, com `"ab=cd"` |
| `PGUSER = postgres` | divide-a no `=`, e os espaços ficam | `"PGUSER "`, com um espaço no fim do nome, e o valor `" postgres"`, com um no início |

Na última linha, o psycopg procura o `PGUSER` e não o encontra. Por isso, cada linha leva o `=` sem espaços nem aspas à volta.

### O psycopg abre a ligação

O Python não fala com o PostgreSQL sozinho. Precisa de uma biblioteca, o **psycopg**, que se instala com o `pip`, como o pytest:

```bash
python3 -m pip install "psycopg[binary]"
```

O `[binary]` instala também a parte que comunica com o servidor, já pronta para o teu sistema. Com o psycopg, e com o `carregar_env` no mesmo ficheiro, a ligação abre-se com uma só chamada:

```python
import psycopg

carregar_env()
with psycopg.connect() as ligacao:
    print("Ligação aberta.")
```

O `psycopg.connect()` sem argumentos vai buscar a ligação às variáveis `PG` do ambiente, que o `carregar_env` lá pôs. Por isso, nenhuma palavra-passe aparece no código. A **ligação** é a conversa do programa com o servidor, como quando entras no `psql`: as consultas correm todas nela.

O `with` fecha a ligação no fim do bloco, como fechava o ficheiro do `with open`.

Se o servidor estiver parado, o `psycopg.connect()` lança um `psycopg.OperationalError`, e a mensagem diz que a ligação falhou, com `Connection refused`, "ligação recusada". Com a palavra-passe errada, a mensagem diz `password authentication failed`, "a autenticação pela palavra-passe falhou". As duas são do mesmo tipo, porque nenhuma é um erro do programa: o problema está no caminho até à base.

### O cursor corre a consulta e traz as linhas

Com a ligação aberta, cada consulta corre num **cursor**, que envia o SQL e guarda a resposta. Abre-se com o `ligacao.cursor()`, também num `with`, dentro do bloco da ligação, e o `execute` envia a consulta:

```python
with psycopg.connect() as ligacao:
    with ligacao.cursor() as cursor:
        cursor.execute("SELECT id, nome, cidade, medalhas FROM treinadores ORDER BY id")
        treinadores = cursor.fetchall()
print(treinadores)
```

```text
[(1, 'Ash', 'Pallet', 0), (2, 'Misty', 'Cerulean', 0), (3, 'Brock', 'Pewter', 0), (4, 'Gary', 'Pallet', 0)]
```

A consulta é um texto do Python, sem o ponto e vírgula, que só o `psql` pede. O `fetchall` devolve as linhas da resposta numa lista, e cada linha é um **tuplo**. Um tuplo é uma sequência de valores entre parênteses curvos, que se lê como uma lista, com o `[0]` e o `[1]`, mas não se muda. Os valores vêm pela ordem das colunas do `SELECT`. O `id` e as medalhas chegam como `int`, e os textos como `str`.

Quando a resposta tem uma só linha, usa-se o `fetchone`, que a devolve sozinha, sem a lista. O `COUNT(*)` dos Pokémon dá o tuplo `(8,)`, com a vírgula que um tuplo de um só valor leva, e o `cursor.fetchone()[0]` tira-lhe o número, 8. O que cada um devolve depende das linhas da resposta:

| Resposta da base | `fetchall()` | `fetchone()` |
| --- | --- | --- |
| quatro linhas, os treinadores | uma lista com quatro tuplos | o primeiro tuplo, `(1, 'Ash', 'Pallet', 0)` |
| uma linha, o `COUNT(*)` | `[(8,)]` | `(8,)` |
| nenhuma linha | `[]`, uma lista vazia | `None` |

Cada tipo de dados do PostgreSQL chega como um tipo do Python:

| Na base | No Python | Exemplo, no combate 3 |
| --- | --- | --- |
| `INTEGER` | `int` | `3` |
| `VARCHAR` | `str` | `'Pewter'` |
| `DATE` | `datetime.date` | `datetime.date(2026, 11, 10)` |
| NULL | `None` | o `vencedor_id`, porque o combate 3 ainda não acabou |

Uma data chega como um `datetime.date`, que se pode formatar, como em `f"{data:%d/%m/%Y}"`, que dá `10/11/2026`. O `%d` é o dia, o `%m` o mês e o `%Y` o ano, com quatro algarismos. O NULL chega como `None`, e testa-se com o `is None`, como já fazias no Python.

### O repositório guarda todo o SQL

Um programa que mistura o `input`, o `print` e as consultas fica difícil de ler: para mudar uma consulta, tens de a procurar no meio do resto. E se dois programas fazem a mesma pergunta, o SQL fica escrito duas vezes.

Um **repositório** é a parte do programa que fala com a base: aqui, o ficheiro `repositorio.py`, com uma função para cada pergunta à base. Não tem nada que ver com o repositório do Git: é o mesmo nome, para outra coisa. Cada função recebe a ligação e os valores de que precisa, e devolve valores do Python. Os outros ficheiros do programa importam-no e chamam as funções, sem escreverem SQL:

```python
def contar_pokemons(ligacao):
    """Devolve quantos Pokémon há na base, como um int."""
    with ligacao.cursor() as cursor:
        cursor.execute("SELECT COUNT(*) FROM pokemons")
        return cursor.fetchone()[0]
```

```mermaid
flowchart LR
    programa["pokedex.py: input e print"] --> repositorio["repositorio.py: as funções com o SQL"]
    repositorio --> base[("base ginasio")]
    base --> repositorio
    repositorio --> programa
```

O diagrama mostra o caminho de uma pergunta. O `pokedex.py` chama uma função do repositório, e a função envia o SQL à base. A resposta volta ao `pokedex.py` como valores do Python, como um `int` ou uma lista de tuplos. O repositório é a única parte do programa que fala com a base. O `carregar_env` e o `ligar` também ficam lá, porque são o caminho até ela. O `with repositorio.ligar() as ligacao:` funciona como o `with psycopg.connect() as ligacao:`:

```python
def ligar():
    """Abre uma ligação à base de dados e devolve-a."""
    return psycopg.connect()
```

O `repositorio.py` completo, com o `pokedex.py`, o `captura.py` e o `vitoria.py`, que o usam, está na [versão 05 do exemplo](../exemplos/sql-fundamentos/pokemon/05-integracao-com-o-python/).

## Parte 2: Os valores entram como parâmetros

### Um apóstrofo no valor estraga a consulta

O programa pergunta uma espécie e procura-a na base. Parece natural pôr o que o utilizador escreveu dentro da consulta, com uma f-string:

```python
nome = input("Espécie: ")
cursor.execute(f"SELECT id FROM especies WHERE nome = '{nome}'")
```

Com o Pikachu, funciona. Com o Farfetch'd, um Pokémon com um apóstrofo no nome, a consulta dá erro:

```text
psycopg.errors.SyntaxError: syntax error at or near "d"
LINE 1: SELECT id FROM especies WHERE nome = 'Farfetch'd'
                                                       ^
```

A f-string colou o nome entre as plicas, e o apóstrofo do nome, que é o mesmo carácter da plica, fechou o texto antes do tempo. O PostgreSQL leu o texto `'Farfetch'` e, a seguir, um `d` solto, que não é SQL.

O problema é pior do que um erro. Um utilizador mal-intencionado pode escrever um nome que muda a consulta. Com o nome `x' OR '1'='1`, a consulta fica `WHERE nome = 'x' OR '1'='1'`. A condição é verdadeira em todas as linhas, e a resposta traz as nove espécies, em vez de nenhuma. Chama-se **injeção de SQL**: o que o utilizador escreve passa a ser parte do SQL. Com um `UPDATE` ou um `DELETE`, a injeção muda ou apaga dados.

### O %s passa o valor à parte

O psycopg tem uma forma de enviar o valor separado do texto da consulta. No lugar do valor, a consulta tem um `%s`, e o valor vai num tuplo, a seguir:

```python
cursor.execute("SELECT id FROM especies WHERE nome = %s", (nome,))
```

O `%s` é um **parâmetro** da consulta: marca o sítio de um valor. É o mesmo nome dos parâmetros de uma função, para outra coisa. O psycopg envia o texto e o valor ao servidor em separado, e o servidor sabe que o valor é um valor, e nunca SQL. O mesmo texto, nas duas formas:

| O utilizador escreve | Com a f-string, o servidor lê | Com o `%s`, o servidor procura |
| --- | --- | --- |
| `Pikachu` | `WHERE nome = 'Pikachu'` | a espécie Pikachu |
| `Farfetch'd` | `WHERE nome = 'Farfetch'd'`, e a consulta dá erro | a espécie Farfetch'd, que não está na base |
| `x' OR '1'='1` | `WHERE nome = 'x' OR '1'='1'`, e vêm todas | uma espécie com esse nome estranho, que não existe |

Quatro pormenores do `%s`:

- os valores vão sempre num tuplo, mesmo quando é um só, e por isso a vírgula do `(nome,)` faz falta. Sem ela, o `("Gary")` é só um texto entre parênteses, e o `execute` recusa-o com `query parameters should be a sequence or a mapping, got str`;
- o `%s` não se escreve entre plicas, ao contrário dos textos no `psql`: o psycopg trata das plicas e dos apóstrofos;
- serve para qualquer tipo. Um número, uma data e o `None`, que vai como NULL, passam da mesma maneira. Numa condição, o `= %s` com o `None` fica `= NULL`, que nunca é verdadeiro, como no tema 03. O que não tem valor procura-se com o `IS NULL`, escrito no texto da consulta. Num `SET`, o `= %s` com o `None` funciona, e deixa a coluna sem valor;
- com vários valores, há vários `%s`, e os valores vão no tuplo pela mesma ordem, como em `(especie_id, treinador_id)`.

```mermaid
flowchart LR
    texto["Texto da consulta, com %s"] --> servidor["Servidor"]
    valor["Valor: Farfetch'd"] --> servidor
    servidor --> resposta["Resposta: o valor nunca foi lido como SQL"]
```

As duas partes chegam ao servidor por caminhos separados: o texto da consulta é SQL, e o valor é só um valor. Com a f-string, chegavam juntas, num só texto, e o servidor não as podia distinguir. É por isso que nenhum valor de um utilizador entra no texto de uma consulta: todos entram como parâmetros.

### Os nomes de tabelas e de colunas não são parâmetros

O `%s` passa valores, e não nomes. Uma consulta com `ORDER BY %s` e o tuplo `("vida",)` não ordena pela vida. Ordena pelo texto `'vida'`, que é igual em todas as linhas, e a ordem fica a que o servidor quiser. E uma coluna escolhida pelo utilizador nunca se cola numa f-string tal como ele a escreveu, pela mesma razão da injeção.

Quando o utilizador escolhe uma coluna, o programa aceita só os nomes de uma lista fechada, que ele próprio conhece, e recusa os outros:

```python
COLUNAS_DE_ORDEM = ["vida", "ataque"]

if coluna not in COLUNAS_DE_ORDEM:
    raise ValueError(f"Não se pode ordenar pela coluna {coluna}.")
cursor.execute(f"SELECT id, vida, ataque FROM pokemons ORDER BY {coluna}")
```

Só depois do `if`, a coluna entra na f-string da consulta. O texto que entra é sempre igual a um dos nomes da lista, que o programador escreveu, e qualquer outro é recusado antes de chegar à base.

## Parte 3: Mudar dados a partir do Python

### O INSERT do Python precisa do commit

Um `INSERT` corre num cursor, como uma consulta, com os valores como parâmetros. A captura de um Squirtle pelo Ash, com a alcunha Gota d'Água:

```python
def registar_captura(ligacao, treinador_id, especie_id, alcunha, vida, ataque):
    """Guarda na base um Pokémon novo, capturado por um treinador."""
    with ligacao.cursor() as cursor:
        cursor.execute(
            """
            INSERT INTO pokemons (especie_id, treinador_id, alcunha, vida, ataque)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (especie_id, treinador_id, alcunha, vida, ataque),
        )
```

A captura do Ash, o treinador 1, com um Squirtle, a espécie 2, é a chamada `registar_captura(ligacao, 1, 2, "Gota d'Água", 100, 30)`. O apóstrofo da Gota d'Água entra como uma letra, porque vai como parâmetro. O comando ocupa várias linhas, num texto com três aspas, e cada `%s` corresponde a um valor do tuplo, pela ordem.

No `psql`, sem o `BEGIN`, cada comando ficava confirmado logo. O psycopg faz o contrário: o primeiro comando de uma ligação abre uma transação. As mudanças só ficam guardadas com o commit, o `COMMIT` do tema 03, que o psycopg envia por ti. Se a ligação fechar sem ele, a transação é desfeita, como no `\q` com uma transação aberta, no tema 03.

O `with psycopg.connect()` trata disso, conforme a maneira como o bloco acaba, e depois fecha a ligação:

| Como acaba o bloco do `with` | O que o psycopg faz | A captura |
| --- | --- | --- |
| chega à última linha | o commit | fica guardada |
| sai com um `return` | o commit | fica guardada |
| sai com uma exceção | o rollback | é desfeita |
| apanha, lá dentro, a exceção de um comando recusado, e chega à última linha | tenta o commit, mas a transação já estava abortada | perde-se, sem nenhum aviso |

O último caso é a transação abortada do tema 03. Um comando recusado estraga a transação inteira, também o que tinha corrido bem antes dele. Por isso, a exceção de um comando apanha-se por fora do `with`, como se vê mais abaixo.

Sem o `with`, abre-se a ligação com `ligacao = psycopg.connect()`, e o commit pede-se com o `ligacao.commit()`. Um `ligacao.close()` sem o `ligacao.commit()` antes perde a captura, sem nenhum erro.

### Uma operação com várias mudanças faz-se numa transação

O Ash venceu o combate 3, contra o Brock, e ganhou a medalha de Pewter. São duas mudanças: o vencedor do combate e as medalhas do Ash. Ou ficam as duas, ou nenhuma, como a troca de Pokémon do tema 03.

O `ligacao.transaction()`, num `with`, junta as mudanças numa transação. Se uma delas falhar, a transação é desfeita, e a exceção sai do bloco:

```python
def registar_vitoria(ligacao, combate_id, vencedor_id):
    """Regista o vencedor de um combate e dá-lhe uma medalha, tudo ou nada."""
    with ligacao.transaction():
        with ligacao.cursor() as cursor:
            cursor.execute(
                "UPDATE combates SET vencedor_id = %s WHERE id = %s",
                (vencedor_id, combate_id),
            )
            cursor.execute(
                "UPDATE treinadores SET medalhas = medalhas + 1 WHERE id = %s",
                (vencedor_id,),
            )
```

Com o vencedor 1, o Ash, as duas mudanças ficam: o combate 3 passa a ter vencedor, e o Ash fica com 1 medalha. O commit faz-se no fim, como o de uma captura.

Imagina agora que, na base acabada de construir, o Ash já tinha as oito medalhas, depois de um `UPDATE treinadores SET medalhas = 8 WHERE id = 1;` no `psql`. O segundo `UPDATE` é recusado pelo `CHECK` das medalhas, porque a nona passa do limite, e o psycopg lança um `psycopg.errors.CheckViolation`:

| Depois de | O vencedor do combate 3 que a transação vê | O vencedor guardado na base |
| --- | --- | --- |
| começar a transação | nenhum | nenhum |
| o primeiro `UPDATE` | o Ash | nenhum |
| o segundo `UPDATE`, recusado | a transação é desfeita | nenhum |

```mermaid
flowchart LR
    um["1.º UPDATE: o vencedor do combate"] --> dois["2.º UPDATE: a medalha"]
    dois -- corre bem --> fica["As duas mudanças ficam"]
    dois -- é recusado --> desfaz["As duas são desfeitas"]
    desfaz --> sai["A exceção sai do with"]
```

O combate 3 continua sem vencedor. A primeira mudança tinha corrido bem, e também foi desfeita, antes de a exceção sair da função.

O `with` da ligação também desfaria as duas mudanças, mas só se a exceção saísse dele. Com o `ligacao.transaction()`, é a própria função que garante o tudo ou nada, seja qual for o programa que a chama. Um programa pode registar três vitórias seguidas na mesma ligação, apanhar a exceção da segunda e continuar: a segunda fica desfeita, e a primeira e a terceira ficam guardadas.

A transação só desfaz quando há um erro, e um `UPDATE` que não encontra nenhuma linha não é um erro. Com o combate 99, que não existe, o Ash ganhava a medalha na mesma. Esse caso é o programa que o recusa, com uma pergunta à base antes de a mudar, como no exemplo guiado.

Cada restrição tem a sua exceção, no módulo `psycopg.errors`, com o nome da regra. O `CheckViolation` é a do `CHECK`, e o `UniqueViolation` a do `UNIQUE`. O `ForeignKeyViolation` é a da chave estrangeira, como num vencedor 9, que não existe. Todas descendem do `psycopg.Error`, como o `OperationalError`: são uma família, como as exceções do ginásio.

### A base diz o número da linha acabada de criar

O Ash capturou um Vulpix, uma espécie que ainda não está na base. São duas mudanças, a espécie nova e o Pokémon, e ou ficam as duas, ou nenhuma. Mas o Pokémon precisa do `especie_id`, e quem dá esse número é a base, no `INSERT` da espécie.

O nome das espécies é `UNIQUE`, e por isso serve para encontrar a linha nova. A pergunta faz-se dentro da mesma transação, que já vê o que ela própria mudou:

```python
with ligacao.transaction():
    with ligacao.cursor() as cursor:
        cursor.execute(
            "INSERT INTO especies (nome, tipo_id) VALUES (%s, %s)",
            ("Vulpix", 1),
        )
        cursor.execute("SELECT id FROM especies WHERE nome = %s", ("Vulpix",))
        especie_id = cursor.fetchone()[0]
    registar_captura(ligacao, 1, especie_id, None, 90, 30)
```

Na base acabada de construir, o `especie_id` do Vulpix é o 10. Não o adivinhes com uma conta, como "as espécies são nove, a nova é a 10". Um `INSERT` recusado gasta um número, como viste em [A base pode dar o número da chave primária](02-ddl-e-integridade.md#a-base-pode-dar-o-número-da-chave-primária), no tema 02, e a conta falha.

<details>
<summary>Para ires mais longe: o RETURNING</summary>

No PostgreSQL, o próprio `INSERT` pode devolver o número, com o `RETURNING id` no fim: `INSERT INTO especies (nome, tipo_id) VALUES (%s, %s) RETURNING id`. O `cursor.fetchone()[0]`, logo a seguir, dá o número, sem outra consulta. Serve também quando nenhuma coluna é `UNIQUE`. Nem todos os SGBD têm o `RETURNING`.

</details>

### Um erro da base chega ao utilizador como uma mensagem

Se o programa não apanhar a exceção, o utilizador vê o traceback do Python, com a mensagem do PostgreSQL em inglês e os nomes internos das restrições. Não lhe serve, e mostra como a base é por dentro.

A exceção apanha-se com o `try` e o `except` do Python, e o utilizador recebe uma frase que entende. O `try` fica por fora do `with` da ligação:

```python
try:
    with repositorio.ligar() as ligacao:
        repositorio.registar_vitoria(ligacao, combate_id, vencedor_id)
except psycopg.errors.ForeignKeyViolation:
    print(f"Não há nenhum treinador com o número {vencedor_id}. Nada mudou.")
except psycopg.errors.CheckViolation:
    print(f"O treinador {vencedor_id} já tem as oito medalhas. Nada mudou.")
except psycopg.OperationalError:
    print("Não foi possível ligar à base. Confirma o servidor e o ficheiro .env.")
```

Com o `try` por fora, a exceção sai primeiro do `with`, e só depois chega ao `except`:

| Caso | Onde nasce a exceção | O que fazem os dois `with` | O `except` |
| --- | --- | --- | --- |
| O vencedor 9 | no primeiro `UPDATE` | o da transação desfaz, e o da ligação fecha | `ForeignKeyViolation` |
| O Ash com oito medalhas | no segundo `UPDATE` | o da transação desfaz, e o da ligação fecha | `CheckViolation` |
| O servidor parado | no `repositorio.ligar()`, na própria linha do `with` | nenhum chega a abrir | `OperationalError` |

Um `try` por dentro do `with` não apanhava o terceiro caso, porque a ligação falha antes de o bloco começar. O utilizador recebe só a frase de cada caso, sem a mensagem do PostgreSQL.

## Parte 4: Só os privilégios de que o programa precisa

### O utilizador da base só pode o que o programa precisa

Nesta parte, um utilizador não é a pessoa que escreve no teclado: é a conta com que o programa entra na base. Até aqui, é o `postgres`, que pode tudo: apagar tabelas, apagar bases e criar utilizadores. Quem descobrir a palavra-passe do `.env`, ou uma injeção de SQL esquecida no programa, pode fazer o mesmo.

Por isso, o programa passa a entrar com um utilizador próprio, que só pode fazer o que o programa faz. É o **princípio do menor privilégio**: cada utilizador tem só os privilégios de que precisa. Um **privilégio** é uma autorização para um comando numa tabela, como o `SELECT` nos treinadores.

No PostgreSQL, um utilizador chama-se `ROLE`, "papel". Cria-se no `psql`, como `postgres`, uma só vez, porque os utilizadores são do servidor, e não de uma base:

```sql
CREATE ROLE ginasio_app LOGIN;
```

O `LOGIN` deixa-o entrar no servidor. A palavra-passe dá-se a seguir, com o comando do psql `\password ginasio_app`, que a pede duas vezes, sem a mostrar e sem a escrever em nenhum ficheiro. No `.env`, o `PGUSER` passa a `ginasio_app`, e o `PGPASSWORD` à palavra-passe nova. A linha do `POSTGRES_PASSWORD` não muda.

Um utilizador novo não pode nada nas tabelas. O `GRANT`, "conceder", dá-lhe os privilégios, comando a comando e tabela a tabela:

```sql
GRANT SELECT ON especies, treinadores, pokemons, combates TO ginasio_app;
GRANT INSERT ON pokemons TO ginasio_app;
GRANT UPDATE ON treinadores, combates TO ginasio_app;
```

É a lista do que os programas fazem: leem as espécies, os treinadores e os Pokémon, acrescentam Pokémon e mudam treinadores e combates. Um `UPDATE` com um `WHERE` também lê a tabela, para encontrar as linhas, e por isso precisa do `SELECT`. É o caso dos combates, que nenhum programa lê de outra maneira. O resto é recusado. Um `DELETE` dos Pokémon, feito pelo `ginasio_app`, dá:

```text
ERROR:  permission denied for table pokemons
```

A mensagem diz que não há autorização para a tabela `pokemons`. Para a veres, entra no `psql` com `-U ginasio_app`. O `docker compose exec` corre o `psql` dentro do Docker, junto do servidor, que o deixa entrar sem palavra-passe. O Python entra de fora, pela porta 5433, e precisa dela. No Python, é um `psycopg.errors.InsufficientPrivilege`. Com estes três `GRANT`, a diferença entre os dois utilizadores é esta:

| O que se pede | `postgres` | `ginasio_app` |
| --- | --- | --- |
| Ler os Pokémon | pode | pode |
| Acrescentar um Pokémon | pode | pode |
| Apagar um Pokémon | pode | não pode |
| Ler os tipos, que nenhum programa usa | pode | não pode |
| Apagar uma tabela | pode | não pode |

Os privilégios são de cada tabela, e o `esquema.sql` apaga as tabelas e cria-as de novo. Por isso, os `GRANT` ficam num ficheiro, o `privilegios.sql`, que corre sempre depois do esquema e dos dados, no `psql`, como `postgres`, com o `\i privilegios.sql` logo a seguir ao `\i dados.sql`. O utilizador fica, porque é do servidor.

## Exemplo guiado: uma captura pedida ao utilizador

Neste exemplo, um programa pergunta ao utilizador o treinador, a espécie e a alcunha de uma captura, e guarda-a. Usa tudo o que este guia mostrou: a ligação do `.env`, os parâmetros, o commit e as recusas como mensagens.

### O problema

Queremos um programa para registar uma captura. Pergunta o nome do treinador, o nome da espécie e a alcunha, que pode ficar em branco. O Pokémon novo começa com a vida 100 e o ataque 30. O programa recusa um treinador ou uma espécie que não existam, e uma alcunha que o treinador já deu a outro Pokémon, e diz porquê numa frase. Quando recusa, nada muda na base.

### As funções do repositório

O treinador e a espécie chegam pelo nome, e a tabela `pokemons` guarda os números. São duas perguntas à base, uma para cada número, com o nome como parâmetro:

```python
def id_do_treinador(ligacao, nome):
    """Devolve o id do treinador com este nome, ou None se ele não existir."""
    with ligacao.cursor() as cursor:
        cursor.execute("SELECT id FROM treinadores WHERE nome = %s", (nome,))
        linha = cursor.fetchone()
    if linha is None:
        return None
    return linha[0]
```

O `id_da_especie` é igual, com a tabela `especies`, e está no `repositorio.py` da versão 05 do exemplo; para correres este programa, junta-lhe o `id_do_treinador`. Sem nenhuma linha, o `fetchone` devolve `None`, e a função também. A captura é o `registar_captura` da [Parte 3](#o-insert-do-python-precisa-do-commit).

### O programa

```python
"""regista_captura.py: pergunta uma captura ao utilizador e guarda-a na base."""

import psycopg

import repositorio


def main():
    """Pede o treinador, a espécie e a alcunha, e regista a captura."""
    repositorio.carregar_env()
    treinador = input("Treinador: ").strip()
    especie = input("Espécie: ").strip()
    alcunha = input("Alcunha (Enter para nenhuma): ").strip()
    if alcunha == "":
        alcunha = None
    try:
        with repositorio.ligar() as ligacao:
            treinador_id = repositorio.id_do_treinador(ligacao, treinador)
            especie_id = repositorio.id_da_especie(ligacao, especie)
            if treinador_id is None:
                print(f"Não há nenhum treinador chamado {treinador}.")
                return
            if especie_id is None:
                print(f"Não há nenhuma espécie chamada {especie}.")
                return
            repositorio.registar_captura(ligacao, treinador_id, especie_id, alcunha, 100, 30)
    except psycopg.errors.UniqueViolation:
        print(f"{treinador} já tem um Pokémon com a alcunha {alcunha}. Nada mudou.")
        return
    except psycopg.OperationalError:
        print("Não foi possível ligar à base. Confirma o servidor e o ficheiro .env.")
        return
    print(f"{treinador} capturou um {especie}.")


if __name__ == "__main__":
    main()
```

Lê-se de cima para baixo, pela ordem do que o programa faz. Primeiro, as perguntas ao utilizador, com a alcunha em branco a passar a `None`, que vai para a base como NULL: um Pokémon sem alcunha não tem uma alcunha vazia. Depois, dentro do `with`, os dois números, e as duas recusas que o programa consegue ver antes de mudar a base. O `registar_captura` só corre quando os dois existem, e o `with` faz o commit no fim do bloco.

A recusa da alcunha repetida só a base a vê, pelo `UNIQUE (treinador_id, alcunha)` do tema 02. Sai como um `UniqueViolation`, que o `try` por fora do `with` apanha, depois de a transação ser desfeita. Se o `try` estivesse dentro do `with`, a recusa do `INSERT` deixava a transação abortada, como o `ginasio=!#` do tema 03: o comando seguinte dava `current transaction is aborted`.

### Três capturas

Na base acabada de construir, com o `esquema.sql`, o `dados.sql` e o `privilegios.sql`, três capturas seguidas, com as respostas do programa:

| Treinador | Espécie | Alcunha | O programa diz |
| --- | --- | --- | --- |
| Ash | Squirtle | Gota d'Água | `Ash capturou um Squirtle.` |
| Ash | Farfetch'd | (em branco) | `Não há nenhuma espécie chamada Farfetch'd.` |
| Ash | Squirtle | Gota d'Água | `Ash já tem um Pokémon com a alcunha Gota d'Água. Nada mudou.` |

A primeira guarda o Pokémon 9, com o apóstrofo na alcunha. A segunda procura o Farfetch'd, que não existe, e o apóstrofo não estraga nada, porque vai como parâmetro. A terceira é recusada pela base, e a base continua com os nove Pokémon.

## Erros frequentes

Os erros da instalação, do ficheiro `.env` e dos privilégios estão no laboratório, em [Se alguma coisa falhar](laboratorios/05-integracao-com-o-python-laboratorio.md#se-alguma-coisa-falhar).

### `OperationalError: the connection is closed`

O programa usou a ligação depois do fim do `with` que a abriu, por exemplo com um `with ligacao.cursor()` encostado à margem. O servidor está a funcionar: o que está fora do sítio é a consulta. Põe-na dentro do bloco do `with` da ligação.

### `could not determine data type of parameter $1`

O `%s` está entre plicas, como em `WHERE nome = '%s'`. O PostgreSQL leu um texto e ficou com um valor a mais, sem saber para que serve. Tira as plicas: `WHERE nome = %s`.

### `TypeError: 'NoneType' object is not subscriptable` ao usar o resultado

O programa usou o `fetchone()[0]` numa resposta sem linhas, como a de uma espécie que não existe. O `fetchone` devolveu `None`, e o `None` não tem o elemento 0. Testa a resposta antes, com o `if linha is None:`, como o `id_do_treinador` do exemplo guiado.

## Palavras novas deste guia

- Variável de ambiente: um valor com um nome que um programa recebe de fora, sem estar no código, como o `PGPASSWORD`.
- psycopg: a biblioteca que liga o Python ao PostgreSQL.
- Ligação: a conversa de um programa com o servidor, onde correm as consultas.
- Cursor: o objeto que envia uma consulta pela ligação e guarda a resposta.
- Tuplo: uma sequência de valores entre parênteses, que se lê como uma lista e não se muda; o psycopg devolve cada linha num tuplo.
- Repositório: a parte do programa que fala com a base, com uma função para cada pergunta; não é o repositório do Git.
- Injeção de SQL: o que um utilizador escreve passar a ser parte do SQL de uma consulta.
- Parâmetro de uma consulta: o `%s` que marca o sítio de um valor na consulta, enviado à parte.
- Privilégio: a autorização de um utilizador da base para um comando numa tabela, dada com o `GRANT`.
- Princípio do menor privilégio: cada utilizador tem só os privilégios de que precisa.

## O que vem a seguir

No SQL avançado, as consultas compõem-se umas dentro das outras, com as subconsultas e as vistas, e as transações aprofundam-se, com duas sessões ao mesmo tempo.

## Para saber mais

- [O psycopg: o básico](https://www.psycopg.org/psycopg3/docs/basic/usage.html): a ligação, o cursor e o `execute`, na documentação do psycopg, em inglês.
- [Os parâmetros](https://www.psycopg.org/psycopg3/docs/basic/params.html): o `%s`, e porque é que nunca se cola um valor no texto da consulta, em inglês.
- [As transações no psycopg](https://www.psycopg.org/psycopg3/docs/basic/transactions.html): o commit, o `with` da ligação e o `ligacao.transaction()`, em inglês.
- [O GRANT](https://www.postgresql.org/docs/17/sql-grant.html): todos os privilégios que o PostgreSQL concede, em inglês.

![Rodapé](../imagens/rodape.png)
