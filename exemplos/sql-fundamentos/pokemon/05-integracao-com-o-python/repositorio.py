"""repositorio.py: as funções que falam com a base de dados ginasio.

Todo o SQL dos programas do ginásio está neste ficheiro. Os programas, como o
pokedex.py, chamam estas funções e recebem valores do Python, sem escreverem
SQL nem saberem como a base os guarda.
"""

import os

import psycopg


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


def ligar():
    """Abre uma ligação à base de dados e devolve-a.

    Sem argumentos, o psycopg.connect() usa as variáveis PG do ambiente, que o
    carregar_env lá pôs. Por isso, nenhuma palavra-passe aparece no código.
    """
    return psycopg.connect()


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
