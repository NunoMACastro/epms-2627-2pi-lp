![Cabeçalho](../../imagens/cabecalho.png)

# Laboratório: Integração com o Python

## O que vais construir

Vais escrever três programas em Python que falam com a base `ginasio`. O `pokedex.py` diz que treinadores têm uma espécie, o `captura.py` regista uma captura, e o `vitoria.py` regista a vitória de um combate numa transação. Todo o SQL fica num quarto ficheiro, o `repositorio.py`, e os programas entram na base com um utilizador que só pode o que eles fazem. No fim, a pasta do projeto tem, além do que já tinha, estes ficheiros:

```text
pokemon-sql/
├── .env.example
├── captura.py
├── pokedex.py
├── privilegios.sql
├── repositorio.py
└── vitoria.py
```

1. [Fase 1: O programa lê a ligação do .env](#fase-1-o-programa-lê-a-ligação-do-env)
2. [Fase 2: O psycopg abre a ligação](#fase-2-o-psycopg-abre-a-ligação)
3. [Fase 3: O cursor corre a consulta e traz as linhas](#fase-3-o-cursor-corre-a-consulta-e-traz-as-linhas)
4. [Fase 4: Um apóstrofo no valor estraga a consulta](#fase-4-um-apóstrofo-no-valor-estraga-a-consulta)
5. [Fase 5: O %s passa o valor à parte](#fase-5-o-s-passa-o-valor-à-parte)
6. [Fase 6: O INSERT do Python precisa do commit](#fase-6-o-insert-do-python-precisa-do-commit)
7. [Fase 7: Uma operação com várias mudanças faz-se numa transação](#fase-7-uma-operação-com-várias-mudanças-faz-se-numa-transação)
8. [Fase 8: Um erro da base chega ao utilizador como uma mensagem](#fase-8-um-erro-da-base-chega-ao-utilizador-como-uma-mensagem)
9. [Fase 9: O utilizador da base só pode o que o programa precisa](#fase-9-o-utilizador-da-base-só-pode-o-que-o-programa-precisa)

## O que precisas

- O Docker Desktop, aberto: o `docker info`, no terminal, responde sem erro.
- O VS Code, onde escreves os ficheiros e abres o terminal.
- O Python 3.9 ou mais recente: o `python3 --version` responde com a versão. No Windows, o comando pode ser `py --version`.
- A pasta `pokemon-sql` do laboratório do tema 04. Se não a tiveres, cria-a como diz o "Como correr" da [versão 04 do exemplo dos Pokémon](../../exemplos/sql-fundamentos/pokemon/README.md#como-correr-a-versão-04), e volta aqui.

## Preparar o projeto

1. Abre a pasta `pokemon-sql` e um terminal no VS Code, e arranca o servidor, se estiver parado:

   ```bash
   docker compose up -d
   ```

   O que deves ver, no fim: a linha do servidor, `pokemon-sql-db-1`, com `Running` ou `Started`.

2. Reconstrói a base, para os resultados deste laboratório serem os do `dados.sql`. Entra no `psql`, corre os dois ficheiros e sai:

   ```bash
   docker compose exec db psql -U postgres -d ginasio
   ```

   No `psql`, escreve `\i esquema.sql`, depois `\i dados.sql`, e por fim `\q`. O que deves ver: cinco linhas `DROP TABLE` e cinco `CREATE TABLE`, depois oito linhas `INSERT`, a acabar em `INSERT 0 2`, `INSERT 0 2` e `INSERT 0 1`, e o terminal normal outra vez. Os programas deste laboratório correm no terminal normal, e não no `psql`.

3. Instala o psycopg, a biblioteca que liga o Python ao PostgreSQL. O comando descarrega-o da internet e junta-o ao teu Python:

   ```bash
   python3 -m pip install "psycopg[binary]"
   ```

   No Windows, em todo o laboratório, escreve `py` onde está `python3`, como em `py -m pip install "psycopg[binary]"` e em `py pokedex.py`. O que deves ver, no fim: uma linha a começar por `Successfully installed`, com o `psycopg`, ou `Requirement already satisfied`, se já o tinhas. Depois dela, pode aparecer um `WARNING` a dizer que há uma versão nova do `pip`: não faz mal, e não precisas de o atualizar. Se o `pip` recusar a instalação, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

4. Confirma que o Python o encontra:

   ```bash
   python3 -c "import psycopg; print(psycopg.__version__)"
   ```

   O que deves ver: a versão, como `3.3.5`. Num Python 3.9, o `pip` instala uma versão anterior, como a `3.2.13`, e o laboratório funciona igual.

## Fase 1: O programa lê a ligação do .env

Juntas ao `.env` as linhas que dizem ao Python onde está a base e com que utilizador entra, e escreves a função que as lê. A palavra-passe fica no `.env`, que não vai para o Git, e nunca no código. Rever: [O programa lê a ligação do .env](../05-integracao-com-o-python.md#o-programa-lê-a-ligação-do-env).

1. No fim do teu `.env`, numa linha nova a seguir à do `POSTGRES_PASSWORD`, acrescenta estas linhas e, a seguir ao `PGPASSWORD=`, escreve a mesma palavra-passe que tens no `POSTGRES_PASSWORD`:

   ```text
   PGHOST=127.0.0.1
   PGPORT=5433
   PGDATABASE=ginasio
   PGUSER=postgres
   PGPASSWORD=
   ```

   Por agora, o programa entra como `postgres`, o utilizador do servidor. Na fase 9, passa a ter um utilizador próprio.

2. Quando um programa importa o `repositorio.py`, o Python pode criar uma pasta `__pycache__`, que não vai para o Git. Em alguns computadores, ela não aparece, e não faz mal. Troca o conteúdo do teu `.gitignore` por este:

   ```text
   # .gitignore: o que o Git deixa de fora nesta pasta.
   # O .env tem as palavras-passe e nunca vai para o Git.
   .env
   # A pasta que o Python cria ao importar o repositorio.py.
   __pycache__/
   ```

3. Cria o ficheiro `repositorio.py`, na pasta do projeto, com este conteúdo:

   ```python
   """repositorio.py: as funções que falam com a base de dados ginasio.

   Todo o SQL dos programas do ginásio está neste ficheiro. Os programas, como o
   pokedex.py, chamam estas funções e recebem valores do Python, sem escreverem
   SQL nem saberem como a base os guarda.
   """

   import os


   def carregar_env(caminho=".env"):
       """Lê o ficheiro .env e põe cada variável no ambiente do programa.

       Cada linha do ficheiro tem a forma NOME=valor, sem aspas. As linhas vazias
       e as que começam por # ficam de fora. Não devolve nada: muda o os.environ,
       onde o psycopg vai buscar as variáveis PGHOST, PGPORT, PGDATABASE, PGUSER
       e PGPASSWORD.

       caminho: o caminho do ficheiro .env, por omissão o da pasta em que o
       terminal está, que pode não ser a pasta do programa.
       """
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

4. Cria o ficheiro `pokedex.py`, que mostra a base e o endereço, mas nunca a palavra-passe: o que aparece no ecrã pode ser visto ou copiado.

   ```python
   """pokedex.py: o programa do ginásio, que usa a base pelo repositorio.py."""

   import os

   import repositorio


   def main():
       """Lê o .env e mostra a que base o programa se vai ligar."""
       repositorio.carregar_env()
       print(f"A base é a {os.environ['PGDATABASE']}, no {os.environ['PGHOST']}.")


   if __name__ == "__main__":
       main()
   ```

5. Corre o programa, no terminal normal, na pasta do projeto:

   ```bash
   python3 pokedex.py
   ```

   O que deves ver: `A base é a ginasio, no 127.0.0.1.`. O programa leu o `.env` e encontrou as variáveis no `os.environ`. Se aparecer um `FileNotFoundError` ou um `ValueError`, vê [Se alguma coisa falhar](#se-alguma-coisa-falhar).

### Paragem 1

O `repositorio.py` lê o `.env`, e o `pokedex.py` usa-o.

## Fase 2: O psycopg abre a ligação

Abres a primeira ligação à base, com o `psycopg.connect()`, que vai buscar as variáveis `PG` ao ambiente. O `with` fecha-a no fim. Rever: [O psycopg abre a ligação](../05-integracao-com-o-python.md#o-psycopg-abre-a-ligação).

1. No `repositorio.py`, troca a linha `import os` por estas três linhas, com o `import psycopg` separado por uma linha em branco:

   ```python
   import os

   import psycopg
   ```

2. No fim do `repositorio.py`, acrescenta a função que abre a ligação:

   ```python


   def ligar():
       """Abre uma ligação à base de dados e devolve-a.

       Sem argumentos, o psycopg.connect() usa as variáveis PG do ambiente, que o
       carregar_env lá pôs. Por isso, nenhuma palavra-passe aparece no código.
       """
       return psycopg.connect()
   ```

3. Troca o conteúdo do `pokedex.py` por este. Já não importa o `os`: quem usa o `os.environ` é o repositório, e o psycopg lê as variáveis sozinho.

   ```python
   """pokedex.py: o programa do ginásio, que usa a base pelo repositorio.py."""

   import repositorio


   def main():
       """Lê o .env e abre uma ligação à base."""
       repositorio.carregar_env()
       with repositorio.ligar() as ligacao:
           print("Ligação aberta à base.")


   if __name__ == "__main__":
       main()
   ```

4. Corre `python3 pokedex.py`. O que deves ver: `Ligação aberta à base.`. O programa entrou no servidor, com os valores do `.env`.

5. Provoca um erro de propósito: desliga o servidor com `docker compose stop` e corre outra vez `python3 pokedex.py`. O que deves ver, no fim: uma linha que começa por `psycopg.OperationalError: connection failed:` e tem `Connection refused`. Não há servidor à escuta na porta 5433. Arranca-o outra vez com `docker compose up -d`.

### Paragem 2

O programa abre uma ligação à base sem ter a palavra-passe no código.

## Fase 3: O cursor corre a consulta e traz as linhas

Escreves as primeiras perguntas à base, no repositório, e vês como o psycopg devolve as linhas. O `pokedex.py` chama as funções e não tem SQL. Rever: [O cursor corre a consulta e traz as linhas](../05-integracao-com-o-python.md#o-cursor-corre-a-consulta-e-traz-as-linhas) e [O repositório guarda todo o SQL](../05-integracao-com-o-python.md#o-repositório-guarda-todo-o-sql).

1. No fim do `repositorio.py`, acrescenta as duas funções:

   ```python


   def contar_pokemons(ligacao):
       """Devolve quantos Pokémon há na base, como um int.

       ligacao: uma ligação aberta, como a que o ligar() devolve.
       """
       with ligacao.cursor() as cursor:
           cursor.execute("SELECT COUNT(*) FROM pokemons")
           # O fetchone devolve a única linha da resposta, como um tuplo com
           # uma coluna; o [0] tira-lhe o número.
           return cursor.fetchone()[0]


   def listar_treinadores(ligacao):
       """Devolve os treinadores, por ordem do id.

       Devolve uma lista de tuplos (id, nome, cidade, medalhas), um por treinador.
       ligacao: uma ligação aberta.
       """
       with ligacao.cursor() as cursor:
           cursor.execute("SELECT id, nome, cidade, medalhas FROM treinadores ORDER BY id")
           return cursor.fetchall()
   ```

2. Troca o conteúdo do `pokedex.py` por este:

   ```python
   """pokedex.py: o programa do ginásio, que usa a base pelo repositorio.py."""

   import repositorio


   def main():
       """Mostra quantos Pokémon há e os treinadores, como a base os devolve."""
       repositorio.carregar_env()
       with repositorio.ligar() as ligacao:
           print(f"Há {repositorio.contar_pokemons(ligacao)} Pokémon na base.")
           for treinador in repositorio.listar_treinadores(ligacao):
               print(treinador)


   if __name__ == "__main__":
       main()
   ```

3. Antes de correres, prevê: em que forma aparece cada treinador? Depois, corre `python3 pokedex.py`. O que deves ver:

   ```text
   Há 8 Pokémon na base.
   (1, 'Ash', 'Pallet', 0)
   (2, 'Misty', 'Cerulean', 0)
   (3, 'Brock', 'Pewter', 0)
   (4, 'Gary', 'Pallet', 0)
   ```

   Cada treinador é um tuplo, com os valores pela ordem das colunas do `SELECT`. O `id` e as medalhas são `int`, e o nome e a cidade são `str`.

4. Mostra só o nome de cada treinador: no `for`, troca o `print(treinador)` por `print(treinador[1])`, e corre outra vez. O que deves ver: o Ash, a Misty, o Brock e o Gary, um por linha. O `[1]` é o segundo valor do tuplo.

### Paragem 3

O repositório tem duas perguntas à base, e o `pokedex.py` mostra as respostas.

## Fase 4: Um apóstrofo no valor estraga a consulta

Escreves uma pergunta com um valor do utilizador, colado no texto da consulta com uma f-string, e vês o que acontece com um apóstrofo e com um nome mal-intencionado. Esta versão está errada de propósito. Rever: [Um apóstrofo no valor estraga a consulta](../05-integracao-com-o-python.md#um-apóstrofo-no-valor-estraga-a-consulta).

1. No fim do `repositorio.py`, acrescenta esta função, errada de propósito:

   ```python


   def treinadores_da_especie(ligacao, especie):
       """Devolve os nomes dos treinadores que têm um Pokémon desta espécie.

       Esta versão está errada de propósito: cola o nome da espécie no texto da
       consulta, e um apóstrofo no nome estraga-a.
       """
       with ligacao.cursor() as cursor:
           cursor.execute(
               f"""
               SELECT DISTINCT t.nome
               FROM treinadores AS t
               JOIN pokemons AS p ON p.treinador_id = t.id
               JOIN especies AS e ON p.especie_id = e.id
               WHERE e.nome = '{especie}'
               ORDER BY t.nome
               """
           )
           return cursor.fetchall()
   ```

2. Troca o conteúdo do `pokedex.py` por este, que é a versão final do programa:

   ```python
   """pokedex.py: diz quantos Pokémon há e que treinadores têm uma espécie.

   Lê a ligação do .env, com o repositorio.carregar_env, e usa só as funções do
   repositorio.py. Não tem SQL: as perguntas à base estão todas no repositório.
   """

   import repositorio


   def main():
       """Mostra o número de Pokémon e pergunta uma espécie, para dizer quem a tem."""
       repositorio.carregar_env()
       with repositorio.ligar() as ligacao:
           print(f"Há {repositorio.contar_pokemons(ligacao)} Pokémon na base.")
           especie = input("Espécie: ").strip()
           treinadores = repositorio.treinadores_da_especie(ligacao, especie)
       # Uma lista vazia conta como False: ninguém tem um Pokémon desta espécie.
       if not treinadores:
           print(f"Ninguém tem um {especie}.")
           return
       for treinador in treinadores:
           # Cada treinador é um tuplo só com o nome, no lugar 0.
           print(f"{treinador[0]} tem um {especie}.")


   if __name__ == "__main__":
       main()
   ```

3. Corre `python3 pokedex.py` e escreve `Pikachu`. O que deves ver: `Há 8 Pokémon na base.`, a pergunta, e `Ash tem um Pikachu.`.

4. Corre outra vez e escreve `Farfetch'd`, um Pokémon com um apóstrofo no nome. O que deves ver, no fim:

   ```text
   psycopg.errors.SyntaxError: syntax error at or near "d"
   LINE 6:             WHERE e.nome = 'Farfetch'd'
                                                ^
   ```

   O apóstrofo do nome fechou o texto entre plicas, e o `d` ficou solto.

5. Corre outra vez e escreve `x' OR '1'='1`. O que deves ver: três linhas, `Ash tem um x' OR '1'='1.`, e o mesmo para o Brock e a Misty. O que escreveste passou a ser SQL: a condição ficou verdadeira para todos os Pokémon. É uma injeção de SQL. Num `DELETE` escrito desta maneira, o mesmo nome apagava a tabela inteira.

### Paragem 4

A função funciona com nomes simples e dá erro com um apóstrofo. Com um nome mal-intencionado, devolve o que não devia.

## Fase 5: O %s passa o valor à parte

Corriges a consulta com um `%s` no lugar do valor. O valor vai num tuplo, que o psycopg envia separado do texto da consulta. Rever: [O %s passa o valor à parte](../05-integracao-com-o-python.md#o-s-passa-o-valor-à-parte).

1. No `repositorio.py`, troca a função `treinadores_da_especie` inteira por esta:

   ```python
   def treinadores_da_especie(ligacao, especie):
       """Devolve os nomes dos treinadores que têm um Pokémon desta espécie.

       Devolve uma lista de tuplos (nome,), por ordem do nome, sem repetidos.
       Se ninguém tiver um Pokémon dessa espécie, ou se ela não existir, devolve
       uma lista vazia.
       ligacao: uma ligação aberta.
       especie: o nome da espécie, como está na tabela especies, como "Pikachu".
       """
       with ligacao.cursor() as cursor:
           # O %s marca o sítio do valor, e o valor vai à parte, no tuplo. O
           # psycopg envia-o separado do texto da consulta, e um apóstrofo no
           # nome é só uma letra. O DISTINCT tira os nomes repetidos: um
           # treinador com dois Pokémon da mesma espécie aparece uma só vez.
           cursor.execute(
               """
               SELECT DISTINCT t.nome
               FROM treinadores AS t
               JOIN pokemons AS p ON p.treinador_id = t.id
               JOIN especies AS e ON p.especie_id = e.id
               WHERE e.nome = %s
               ORDER BY t.nome
               """,
               (especie,),
           )
           return cursor.fetchall()
   ```

2. Corre `python3 pokedex.py` três vezes, com `Farfetch'd`, com `x' OR '1'='1` e com `Starmie`. O que deves ver:

   ```text
   Ninguém tem um Farfetch'd.
   Ninguém tem um x' OR '1'='1.
   Misty tem um Starmie.
   ```

   O apóstrofo já não estraga nada, e o nome mal-intencionado é só um nome que nenhuma espécie tem.

3. Provoca um erro de propósito: tira a vírgula de dentro dos parênteses, para ficar `(especie),`, e corre com `Starmie`. O que deves ver, no fim: `TypeError: query parameters should be a sequence or a mapping, got str`. Sem ela, os parênteses não fazem um tuplo. Volta a pô-la e corre outra vez com `Starmie`: `Misty tem um Starmie.`.

### Paragem 5

O `pokedex.py` está completo, e nenhum valor do utilizador entra no texto da consulta.

## Fase 6: O INSERT do Python precisa do commit

Escreves uma captura com o `INSERT`, com os valores como parâmetros, e confirmas no `psql` que ficou guardada. O `with` da ligação faz o commit no fim do bloco. Rever: [O INSERT do Python precisa do commit](../05-integracao-com-o-python.md#o-insert-do-python-precisa-do-commit).

1. No fim do `repositorio.py`, acrescenta as duas funções:

   ```python


   def id_da_especie(ligacao, nome):
       """Devolve o id da espécie com este nome, ou None se ela não existir.

       ligacao: uma ligação aberta.
       nome: o nome da espécie, como "Squirtle".
       """
       with ligacao.cursor() as cursor:
           cursor.execute("SELECT id FROM especies WHERE nome = %s", (nome,))
           linha = cursor.fetchone()
       # Sem nenhuma linha, o fetchone devolve None, e não um tuplo.
       if linha is None:
           return None
       return linha[0]


   def registar_captura(ligacao, treinador_id, especie_id, alcunha, vida, ataque):
       """Guarda na base um Pokémon novo, capturado por um treinador.

       Não devolve nada. A linha só fica guardada quando a transação da ligação
       for confirmada, no fim do bloco with da ligação, ou com o ligacao.commit().
       ligacao: uma ligação aberta.
       treinador_id: o id do treinador que o capturou.
       especie_id: o id da espécie.
       alcunha: o texto da alcunha, ou None, se não tiver.
       vida: a vida, de 0 a 150.
       ataque: o ataque, de 1 a 50.
       """
       with ligacao.cursor() as cursor:
           cursor.execute(
               """
               INSERT INTO pokemons (especie_id, treinador_id, alcunha, vida, ataque)
               VALUES (%s, %s, %s, %s, %s)
               """,
               (especie_id, treinador_id, alcunha, vida, ataque),
           )
   ```

2. Cria o ficheiro `captura.py`, com este conteúdo:

   ```python
   """captura.py: regista na base um Pokémon que o Ash acabou de capturar.

   Pergunta a espécie e a alcunha, e guarda o Pokémon com o repositorio.py. O
   Pokémon novo é sempre do Ash e começa com a vida e o ataque das constantes.
   """

   import repositorio

   # O treinador desta captura é o Ash, o número 1, e o Pokémon novo começa com
   # estes valores, que cabem nos limites da tabela.
   ASH = 1
   VIDA = 100
   ATAQUE = 30


   def main():
       """Pede a espécie e a alcunha, e regista a captura, se a espécie existir."""
       repositorio.carregar_env()
       especie = input("Espécie: ").strip()
       alcunha = input("Alcunha (Enter para nenhuma): ").strip()
       # Sem alcunha, guarda-se o NULL, e não um texto vazio: o Pokémon não tem
       # alcunha nenhuma. O psycopg envia o None do Python como NULL.
       if alcunha == "":
           alcunha = None
       with repositorio.ligar() as ligacao:
           especie_id = repositorio.id_da_especie(ligacao, especie)
           if especie_id is None:
               print(f"Não há nenhuma espécie chamada {especie}.")
               return
           repositorio.registar_captura(ligacao, ASH, especie_id, alcunha, VIDA, ATAQUE)
       # Só aqui, depois do fim do with, a captura está confirmada na base.
       print(f"O Ash capturou um {especie}.")


   if __name__ == "__main__":
       main()
   ```

3. Corre `python3 captura.py`, escreve `Squirtle` e, como alcunha, `Gota d'Água`. O que deves ver: `O Ash capturou um Squirtle.`. O apóstrofo da alcunha foi como parâmetro, e entrou como uma letra.

4. Confirma no `psql`, sem entrares nele, com um só comando:

   ```bash
   docker compose exec db psql -U postgres -d ginasio -c "SELECT id, alcunha FROM pokemons WHERE id >= 9;"
   ```

   O que deves ver: o Pokémon 9, com a alcunha `Gota d'Água`. Se correste o `captura.py` mais vezes, aparecem também as outras capturas. O `-c` corre uma consulta e sai.

5. Corre outra vez `python3 captura.py`, com `Farfetch'd` e uma alcunha qualquer. O que deves ver: `Não há nenhuma espécie chamada Farfetch'd.`. Sem a espécie, o programa não chega ao `INSERT`.

6. Vê o que acontece quando o bloco do `with` não chega ao fim. No `captura.py`, a seguir à linha do `repositorio.registar_captura`, e alinhada com ela, acrescenta esta:

   ```python
           raise RuntimeError("Parou a meio, de propósito.")
   ```

   Corre `python3 captura.py`, com `Pikachu` e a alcunha `Faísca`. O que deves ver, no fim: `RuntimeError: Parou a meio, de propósito.`. Corre outra vez o comando do passo 4: a Faísca não está lá. O `INSERT` tinha corrido, mas a exceção saiu do `with`, e a captura foi desfeita. Apaga a linha que acrescentaste e corre outra vez, com `Pikachu` e `Faísca`: agora fica guardada.

### Paragem 6

O `captura.py` guarda uma captura, e a base confirma-a.

## Fase 7: Uma operação com várias mudanças faz-se numa transação

Escreves a vitória de um combate, com duas mudanças numa transação, e provocas uma falha na segunda, para veres a primeira desfeita. Rever: [Uma operação com várias mudanças faz-se numa transação](../05-integracao-com-o-python.md#uma-operação-com-várias-mudanças-faz-se-numa-transação).

1. No fim do `repositorio.py`, acrescenta a função:

   ```python


   def registar_vitoria(ligacao, combate_id, vencedor_id):
       """Regista o vencedor de um combate e dá-lhe uma medalha, tudo ou nada.

       Quem vence o líder de um ginásio ganha a medalha dele, e por isso o
       vencedor é o desafiante do combate. As duas mudanças correm numa
       transação: se a segunda falhar, a primeira é desfeita, e o combate não
       fica com um vencedor sem a medalha. Não devolve nada; uma recusa da base
       sai como uma exceção do psycopg: o psycopg.errors.ForeignKeyViolation, se
       o vencedor não existir, ou o psycopg.errors.CheckViolation, se ele já
       tiver as oito medalhas.
       ligacao: uma ligação aberta.
       combate_id: o id do combate.
       vencedor_id: o id do treinador que venceu.
       """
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

2. Cria o ficheiro `vitoria.py`, com este conteúdo:

   ```python
   """vitoria.py: regista o vencedor de um combate e a medalha dele, numa transação."""

   import repositorio


   def main():
       """Pede o combate e o vencedor, e regista a vitória."""
       repositorio.carregar_env()
       combate_id = int(input("Combate: "))
       vencedor_id = int(input("Vencedor: "))
       with repositorio.ligar() as ligacao:
           repositorio.registar_vitoria(ligacao, combate_id, vencedor_id)
       print(f"O treinador {vencedor_id} venceu o combate {combate_id} e ganhou uma medalha.")


   if __name__ == "__main__":
       main()
   ```

3. Prepara a falha de propósito: dá ao Ash as oito medalhas, com um comando do `psql`:

   ```bash
   docker compose exec db psql -U postgres -d ginasio -c "UPDATE treinadores SET medalhas = 8 WHERE id = 1;"
   ```

   O que deves ver: `UPDATE 1`.

4. Antes de correres, prevê: com o Ash nas oito medalhas, o combate 3 fica com ele como vencedor? Depois, corre `python3 vitoria.py`, com o combate `3` e, como vencedor, o número `1`, o do Ash. O que deves ver, nas duas últimas linhas:

   ```text
   psycopg.errors.CheckViolation: new row for relation "treinadores" violates check constraint "treinadores_medalhas_check"
   DETAIL:  Failing row contains (1, Ash, Pallet, 9).
   ```

   A nona medalha passa do limite: é o 9 da linha recusada.

5. Confirma o combate 3 com `docker compose exec db psql -U postgres -d ginasio -c "SELECT id, vencedor_id FROM combates WHERE id = 3;"`. O que deves ver: o `vencedor_id` em branco. O primeiro `UPDATE`, que escreveu o Ash como vencedor, também foi desfeito. Com cada `UPDATE` na sua ligação, o primeiro já estaria confirmado, e o combate ficava com um vencedor sem a medalha.

6. Volta a pôr o Ash sem medalhas:

   ```bash
   docker compose exec db psql -U postgres -d ginasio -c "UPDATE treinadores SET medalhas = 0 WHERE id = 1;"
   ```

   Depois, corre outra vez o `python3 vitoria.py`, com `3` e `1`. O que deves ver: `O treinador 1 venceu o combate 3 e ganhou uma medalha.`.

### Paragem 7

A vitória regista-se tudo ou nada: com uma falha na medalha, o vencedor do combate também não fica.

## Fase 8: Um erro da base chega ao utilizador como uma mensagem

Apanhas as recusas da base e o servidor parado com o `try` e o `except`, e o utilizador recebe uma frase, em vez do traceback. Rever: [Um erro da base chega ao utilizador como uma mensagem](../05-integracao-com-o-python.md#um-erro-da-base-chega-ao-utilizador-como-uma-mensagem).

1. Troca o conteúdo do `vitoria.py` por este:

   ```python
   """vitoria.py: regista o vencedor de um combate e a medalha dele, numa transação.

   Pergunta o número do combate e o do vencedor, e usa o repositorio.py. Uma
   recusa da base ou um servidor parado chegam ao utilizador como uma frase, sem
   os pormenores internos do erro.
   """

   import psycopg

   import repositorio


   def main():
       """Pede o combate e o vencedor, e regista a vitória, ou diz porque não."""
       repositorio.carregar_env()
       combate_id = int(input("Combate: "))
       vencedor_id = int(input("Vencedor: "))
       try:
           with repositorio.ligar() as ligacao:
               repositorio.registar_vitoria(ligacao, combate_id, vencedor_id)
       except psycopg.errors.ForeignKeyViolation:
           print(f"Não há nenhum treinador com o número {vencedor_id}. Nada mudou.")
           return
       except psycopg.errors.CheckViolation:
           print(f"O treinador {vencedor_id} já tem as oito medalhas. Nada mudou.")
           return
       except psycopg.OperationalError:
           print("Não foi possível ligar à base. Confirma o servidor e o ficheiro .env.")
           return
       print(f"O treinador {vencedor_id} venceu o combate {combate_id} e ganhou uma medalha.")


   if __name__ == "__main__":
       main()
   ```

2. Corre `python3 vitoria.py`, com o combate `3` e o vencedor `9`. O que deves ver: `Não há nenhum treinador com o número 9. Nada mudou.`.

3. Dá ao Ash as oito medalhas, com o comando do passo 3 da fase 7, e corre `python3 vitoria.py`, com `3` e `1`. O que deves ver: `O treinador 1 já tem as oito medalhas. Nada mudou.`. Depois, volta a pô-lo com uma medalha:

   ```bash
   docker compose exec db psql -U postgres -d ginasio -c "UPDATE treinadores SET medalhas = 1 WHERE id = 1;"
   ```

4. Desliga o servidor com `docker compose stop` e corre outra vez `python3 vitoria.py`, com `3` e `1`. O que deves ver: `Não foi possível ligar à base. Confirma o servidor e o ficheiro .env.`. A exceção saiu da própria linha do `with`, no `repositorio.ligar()`. O `try` apanhou-a porque está por fora.

5. Arranca o servidor outra vez, com `docker compose up -d`.

### Paragem 8

O `vitoria.py` está completo: as duas recusas da base e o servidor parado dão uma frase cada.

## Fase 9: O utilizador da base só pode o que o programa precisa

Crias o utilizador `ginasio_app`, dás-lhe só os privilégios que os três programas usam, e passas o `.env` para ele. Depois, vês a base recusar o que ele não pode fazer. Rever: [O utilizador da base só pode o que o programa precisa](../05-integracao-com-o-python.md#o-utilizador-da-base-só-pode-o-que-o-programa-precisa).

1. Entra no `psql`, como `postgres`, com `docker compose exec db psql -U postgres -d ginasio`, e cria o utilizador:

   ```sql
   CREATE ROLE ginasio_app LOGIN;
   ```

   O que deves ver: `CREATE ROLE`.

2. Dá-lhe uma palavra-passe nova, que inventas, sem espaços, com `\password ginasio_app`. Não a esqueças: vai para o `.env`, no passo 5. O `psql` pede-a duas vezes, e não a mostra enquanto a escreves. O que deves ver: o `ginasio=#` outra vez, sem erro. Se aparecer `Passwords didn't match.`, as duas eram diferentes: escreve outra vez o `\password ginasio_app`.

3. Cria o ficheiro `privilegios.sql`, com este conteúdo:

   ```sql
   -- privilegios.sql: o que o ginasio_app, o utilizador dos programas em Python, pode fazer
   -- na base ginasio. Corre-se no psql, como postgres, ligado à base ginasio, com
   -- \i privilegios.sql, depois do esquema.sql e do dados.sql: o esquema apaga as tabelas,
   -- e os privilégios desaparecem com elas.

   -- Os programas leem as espécies, os treinadores e os Pokémon. O UPDATE do vitoria.py
   -- lê os combates, no WHERE, para encontrar o combate, e por isso também precisa do SELECT.
   GRANT SELECT ON especies, treinadores, pokemons, combates TO ginasio_app;

   -- O captura.py acrescenta Pokémon.
   GRANT INSERT ON pokemons TO ginasio_app;

   -- O vitoria.py muda as medalhas dos treinadores e o vencedor dos combates.
   GRANT UPDATE ON treinadores, combates TO ginasio_app;
   ```

4. No `psql`, reconstrói a base e dá os privilégios, por esta ordem: `\i esquema.sql`, `\i dados.sql` e `\i privilegios.sql`. O que deves ver, no fim: três linhas `GRANT`. Sai com `\q`.

5. No `.env`, troca o `PGUSER=postgres` por `PGUSER=ginasio_app`, e a palavra-passe do `PGPASSWORD` pela do passo 2. Corre `python3 pokedex.py`, com `Starmie`, `python3 captura.py`, com `Squirtle` e `Gota d'Água`, e `python3 vitoria.py`, com `3` e `1`. O que deves ver: as mesmas respostas das fases 5, 6 e 7. Os programas não precisam de mais nada.

6. Provoca uma recusa de propósito: entra no `psql` como `ginasio_app`, com `docker compose exec db psql -U ginasio_app -d ginasio`, e tenta apagar a captura:

   ```sql
   DELETE FROM pokemons WHERE id = 9;
   ```

   O que deves ver: `ERROR:  permission denied for table pokemons`. O `ginasio_app` não tem o `DELETE`. O início da linha também mudou, para `ginasio=>`: o `>` diz que entraste com um utilizador que não pode tudo, ao contrário do `postgres`. O `psql` não te pediu a palavra-passe: o servidor deixa entrar quem chega pelo `docker compose exec`, que corre dentro do Docker. O Python entra de fora, pela porta 5433, e por isso precisa dela. Sai com `\q`.

7. Reconstrói a base sem dares os privilégios: no `psql`, como `postgres`, corre o `\i esquema.sql` e o `\i dados.sql`, e sai. Corre `python3 pokedex.py`. O que deves ver, no fim: `psycopg.errors.InsufficientPrivilege: permission denied for table pokemons`. O esquema apagou as tabelas, e os privilégios desapareceram com elas. Volta ao `psql`, como `postgres`, corre o `\i privilegios.sql`, e o programa funciona outra vez.

8. Cria o ficheiro `.env.example` com este conteúdo. Se já tens um, de uma versão anterior, troca o conteúdo dele por este. Diz os nomes das variáveis, sem as palavras-passe, a quem receber a tua pasta:

   ```text
   # .env.example: o modelo do ficheiro .env, com o nome das variáveis e sem as palavras-passe.
   # Cria um ficheiro .env na mesma pasta, com estas linhas e as tuas palavras-passe a seguir ao =.
   # A primeira é a do servidor, para o Docker. As outras dizem ao Python onde está a base
   # e com que utilizador entra.
   POSTGRES_PASSWORD=
   PGHOST=127.0.0.1
   PGPORT=5433
   PGDATABASE=ginasio
   PGUSER=ginasio_app
   PGPASSWORD=
   ```

### Paragem 9

Os três programas entram na base como `ginasio_app`, que só pode ler quatro tabelas, acrescentar Pokémon e mudar treinadores e combates.

## Se alguma coisa falhar

1. O Docker Desktop está aberto e o servidor está a correr? Corre `docker compose ps`, no terminal normal, na pasta do projeto: o `db` tem de aparecer com `Up`. Se estiver parado, arranca-o com `docker compose up -d`.
2. Estás na pasta do projeto, no terminal normal? Os programas correm no terminal normal, e não no `psql`, na pasta onde estão o `.env` e o `repositorio.py`.
3. Guardaste os ficheiros? O Python corre os ficheiros como estão guardados no disco.
4. Já não te lembras de como se abre a pasta e o terminal? Está em [Preparar o projeto](01-modelo-relacional-e-postgresql-laboratorio.md#preparar-o-projeto), no laboratório do tema 01.

### `ModuleNotFoundError: No module named 'psycopg'`

O Python que corre o programa não tem o psycopg. Instala-o como no passo 3 de [Preparar o projeto](#preparar-o-projeto), com o mesmo comando, `python3` ou `py`, com que corres o programa.

### `error: externally-managed-environment`, ao instalar

Neste computador, o Python do sistema não deixa o `pip` instalar nada. Não tentes contornar a mensagem: fala com o professor, que te diz como fazer nesse computador.

### `Defaulting to user installation because normal site-packages is not writeable`, ao instalar

Não é um erro. A conta com que entraste não pode instalar para todas as contas do computador, e o `pip` instalou o psycopg só para a tua. Confirma com o passo 4 de [Preparar o projeto](#preparar-o-projeto) e continua.

### `FileNotFoundError: [Errno 2] No such file or directory: '.env'`

O `carregar_env` procura o `.env` na pasta em que o terminal está, e não na do programa. Abre o terminal na pasta do projeto, onde está o `.env`, e corre lá o programa.

### `ValueError: not enough values to unpack (expected 2, got 1)`

Uma linha do `.env` não tem o `=`, como uma linha só com `PGHOST`. O `split` deu uma só parte, e o `nome, valor` precisava de duas. Confirma que cada linha tem a forma `NOME=valor`.

### `fe_sendauth: no password supplied`

O Python não encontrou o `PGPASSWORD` no `.env`: falta a palavra-passe a seguir ao `=`, ou a linha tem espaços à volta do `=`. Escreve-a logo a seguir ao `PGPASSWORD=`, sem espaços, e guarda.

### `connection failed` e `Connection refused`

O servidor está parado, ou o Python não encontrou a porta no `.env`. Se a mensagem diz `port 5432`, a linha do `PGPORT` falta ou tem espaços à volta do `=`: tem de ser `PGPORT=5433`. Confirma o servidor com `docker compose ps` e a porta no `.env`.

### `password authentication failed for user`

A palavra-passe do `PGPASSWORD` não é a do utilizador do `PGUSER`. Com o `postgres`, é a mesma do `POSTGRES_PASSWORD`; com o `ginasio_app`, é a do `\password` da fase 9. Se não te lembras dela, dá-lhe outra com o `\password ginasio_app`, como `postgres`.

### `permission denied for table`

O utilizador do `PGUSER` não tem o privilégio para esse comando nessa tabela. Se reconstruíste a base, o esquema apagou as tabelas, e os privilégios foram com elas: falta o `\i privilegios.sql`, como `postgres`. Se não, falta um `GRANT` no `privilegios.sql`.

### `role "ginasio_app" already exists`

O utilizador já foi criado, numa aula anterior. Não faz mal: passa ao passo seguinte da fase 9.

### `duplicate key value violates unique constraint "pokemons_treinador_id_alcunha_key"`

O Ash já tem um Pokémon com essa alcunha, de uma captura anterior. Escreve outra alcunha. Para teres a base como no início, reconstrói-a no `psql`, como `postgres`, com o `\i esquema.sql` e o `\i dados.sql` e, a partir da fase 9, também o `\i privilegios.sql`.

### `TypeError: query parameters should be a sequence or a mapping, got str`

Falta a vírgula num tuplo de um só valor, como em `(especie)`. Sem ela, os parênteses não fazem um tuplo, e o `execute` recebe só o valor. Escreve `(especie,)`, guarda e corre outra vez.

### `syntax error at or near "python3"`

Escreveste o comando do Python dentro do `psql`. Sai com `\q` e corre-o no terminal normal.

## Desafios

1. Escreve um teste do pytest, o `test_repositorio.py`, para o `treinadores_da_especie`: o Pikachu dá o Ash, e o Farfetch'd não dá ninguém. O teste corre numa base de teste, a `ginasio_teste`, construída pelo `esquema.sql`, pelo `dados.sql` e pelo `privilegios.sql`, e nunca na `ginasio`. Pista: o teste pode mudar o `os.environ["PGDATABASE"]` depois do `carregar_env`, antes de abrir a ligação.
2. Junta ao repositório uma função que devolve os Pokémon de um treinador, pelo nome, ordenados pela vida ou pelo ataque, à escolha de quem a chama. A coluna da ordem nunca entra no texto da consulta sem estar numa lista fechada.
3. O `vitoria.py` dá a vitória e a medalha a quem o utilizador escrever, mesmo a um treinador que não foi o desafiante do combate, como o Gary no combate 3. Faz o repositório recusar a vitória de quem não foi o desafiante, com uma mensagem no `vitoria.py`, sem mudar nada na base.

## Antes de terminares

- [ ] O `repositorio.py` tem todo o SQL, e o `pokedex.py`, o `captura.py` e o `vitoria.py` não têm nenhum.
- [ ] Nenhum valor do utilizador entra no texto de uma consulta: todos vão como parâmetros.
- [ ] Nenhuma palavra-passe está nos ficheiros `.py` nem no `.env.example`.
- [ ] Os três programas correm como `ginasio_app`, e o `privilegios.sql` dá-lhe só o que eles usam.
- [ ] No fim da aula, paras o servidor com `docker compose stop`, no terminal normal, na pasta do projeto.

![Rodapé](../../imagens/rodape.png)
