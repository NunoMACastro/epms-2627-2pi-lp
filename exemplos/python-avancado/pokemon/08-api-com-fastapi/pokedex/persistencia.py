"""Guardar e carregar um treinador em JSON, o código das aulas de Python avançado.

Serializar é passar um objeto para uma forma que se guarda num ficheiro, aqui um
texto em JSON; desserializar é o caminho de volta. O JSON só conhece textos,
números, booleanos, listas e dicionários: um Pokémon vai para o ficheiro como um
dicionário com os seus dados, e volta a ser um objeto quando se carrega. O que
se lê de um ficheiro pode ter sido mudado à mão, e por isso nada se aceita sem
ser verificado.
"""

import json
from pathlib import Path

from .erros import DadosInvalidos
from .ginasio import Treinador
from .pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta

# Que classe cria cada tipo sem regeneração, ao carregar. A Planta tem um campo
# a mais e trata-se à parte; um tipo que não está aqui, como "Pedra", é um
# Pokémon simples, da classe-mãe.
CLASSES_POR_TIPO = {"Fogo": PokemonFogo, "Água": PokemonAgua}

CAMPOS_DE_UM_POKEMON = ("nome", "tipo", "vida", "ataque")


def e_inteiro(valor: object) -> bool:
    """Diz se um valor lido do JSON é um número inteiro.

    Em Python, True e False também são int, e o isinstance aceitava-os. O type
    compara a classe exata, e por isso deixa-os de fora.
    """
    return type(valor) is int


def pokemon_para_dicionario(pokemon: Pokemon) -> dict:
    """Devolve um dicionário com os dados de um Pokémon, pronto para o JSON."""
    dados = {"nome": pokemon.nome, "tipo": pokemon.tipo, "vida": pokemon.vida, "ataque": pokemon.ataque}
    # Só as plantas têm regeneração: os outros Pokémon não levam o campo.
    if isinstance(pokemon, PokemonPlanta):
        dados["regeneracao"] = pokemon.regeneracao
    return dados


def pokemon_de_dicionario(dados: object) -> Pokemon:
    """Cria um Pokémon a partir de um dicionário lido do JSON, depois de o verificar.

    Lança DadosInvalidos se não vier um dicionário, se faltar um campo ou se um
    valor tiver o tipo errado. Os limites da vida e do ataque não se verificam
    aqui: são os sets do Pokémon que os corrigem, como na criação.
    """
    if not isinstance(dados, dict):
        raise DadosInvalidos("Cada Pokémon do ficheiro tem de ser um objeto JSON, entre chavetas.")
    for campo in CAMPOS_DE_UM_POKEMON:
        if campo not in dados:
            raise DadosInvalidos(f"Falta o campo {campo} num Pokémon do ficheiro.")
    nome, tipo, vida, ataque = dados["nome"], dados["tipo"], dados["vida"], dados["ataque"]
    if not isinstance(nome, str) or not isinstance(tipo, str):
        raise DadosInvalidos("O nome e o tipo de um Pokémon são textos.")
    if not e_inteiro(vida) or not e_inteiro(ataque):
        raise DadosInvalidos(f"A vida e o ataque de {nome} são números inteiros.")
    if tipo == "Planta":
        regeneracao = dados.get("regeneracao")
        if not e_inteiro(regeneracao):
            raise DadosInvalidos(f"A regeneração de {nome} é um número inteiro.")
        return PokemonPlanta(nome, vida, ataque, regeneracao)
    if tipo in CLASSES_POR_TIPO:
        return CLASSES_POR_TIPO[tipo](nome, vida, ataque)
    return Pokemon(nome, tipo, vida, ataque)


def treinador_para_dicionario(treinador: Treinador) -> dict:
    """Devolve um dicionário com o nome do treinador e a lista da equipa."""
    return {"nome": treinador.nome, "equipa": [pokemon_para_dicionario(pokemon) for pokemon in treinador]}


def treinador_de_dicionario(dados: object) -> Treinador:
    """Cria um treinador a partir de um dicionário lido do JSON, depois de o verificar.

    Cada Pokémon passa pela captura do treinador: uma equipa com mais de seis
    Pokémon lança EquipaCheia, como no jogo.
    """
    if not isinstance(dados, dict) or not isinstance(dados.get("nome"), str) \
            or not isinstance(dados.get("equipa"), list):
        raise DadosInvalidos("O ficheiro tem de ter o nome do treinador, em texto, e a lista da equipa.")
    pokemons = [pokemon_de_dicionario(pokemon) for pokemon in dados["equipa"]]
    return Treinador.com_equipa(dados["nome"], pokemons)


def guardar_treinador(treinador: Treinador, caminho: Path) -> None:
    """Grava o treinador e a equipa no ficheiro do caminho, em JSON."""
    # O ensure_ascii=False deixa o "Água" escrito com acento, e o indent=2
    # parte o texto em linhas, para se ler o ficheiro num editor.
    texto = json.dumps(treinador_para_dicionario(treinador), ensure_ascii=False, indent=2)
    caminho.write_text(texto, encoding="utf-8")


def carregar_treinador(caminho: Path) -> Treinador:
    """Lê o ficheiro do caminho e devolve o treinador, com a equipa.

    Lança DadosInvalidos se o texto não for JSON ou não tiver a forma de um
    treinador, e FileNotFoundError se o ficheiro não existir.
    """
    try:
        dados = json.loads(caminho.read_text(encoding="utf-8"))
    except json.JSONDecodeError as erro:
        raise DadosInvalidos(f"O ficheiro {caminho.name} não é JSON válido: {erro.msg}, na linha {erro.lineno}.")
    return treinador_de_dicionario(dados)
