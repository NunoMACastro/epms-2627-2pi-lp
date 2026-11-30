"""Menu do treinador no terminal: a primeira interface do pacote pokedex.

O menu lê o que o utilizador escolhe, chama os métodos das classes do pacote e
mostra o que acontece, ou a mensagem da exceção quando o jogo recusa. As regras
do jogo estão nas classes, e não aqui: a janela do tkinter usa as mesmas.

Corre-se, a partir da pasta do projeto, com python3 -m pokedex.menu ou, depois
de instalar o pacote, com o comando pokedex-menu.
"""

from pathlib import Path

from .erros import ErroDoGinasio
from .ginasio import Ginasio, Lider, Treinador
from .persistencia import carregar_treinador, guardar_treinador
from .pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

# O ficheiro da equipa fica na pasta de onde se corre o menu.
FICHEIRO_DA_EQUIPA = Path("equipa.json")

OPCOES = """
1. Ver a equipa
2. Capturar um Pokémon
3. Desafiar o ginásio de Cerulean
4. Curar a equipa
5. Guardar a equipa
0. Sair"""


def criar_ginasio() -> Ginasio:
    """Cria o ginásio de Cerulean, com a Misty como líder e dois Pokémon de água."""
    misty = Lider.com_equipa("Misty", [PokemonAgua("Starmie", 120, 35), PokemonAgua("Staryu", 80, 25)])
    return Ginasio("Cerulean", misty)


def criar_ash() -> Treinador:
    """Cria o Ash com a equipa do início: o Charmander e o Bulbasaur."""
    return Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)])


def treinador_inicial() -> Treinador:
    """Carrega o treinador do ficheiro da equipa, se existir; senão, cria o Ash.

    Se o ficheiro existir mas não se puder carregar, lança DadosInvalidos, ou
    EquipaCheia, se a equipa do ficheiro tiver mais de seis Pokémon.
    """
    if FICHEIRO_DA_EQUIPA.exists():
        return carregar_treinador(FICHEIRO_DA_EQUIPA)
    return criar_ash()


def mostrar_equipa(treinador: Treinador) -> None:
    """Escreve uma linha por Pokémon da equipa, com o tipo e a vida."""
    print(f"\nEquipa de {treinador.nome}:")
    for numero, pokemon in enumerate(treinador, start=1):
        print(f"  {numero}. {pokemon.nome} ({pokemon.tipo}), vida {pokemon.vida}")


def pedir_inteiro(pergunta: str) -> int:
    """Pergunta até o utilizador escrever um número inteiro, e devolve-o."""
    while True:
        texto = input(pergunta)
        try:
            return int(texto)
        except ValueError:
            print("Escreve um número inteiro.")


def capturar(treinador: Treinador) -> None:
    """Pergunta os dados de um Pokémon novo e pede ao treinador que o capture.

    Se a equipa estiver cheia, a exceção do treinador sobe para o main, que
    mostra a mensagem.
    """
    nome = input("Nome: ").strip()
    tipo = input("Tipo (Fogo, Água ou Planta): ").strip()
    # O tipo verifica-se logo: não vale a pena pedir os números de um Pokémon
    # que não se pode criar.
    if tipo not in ("Fogo", "Água", "Planta"):
        print(f"Não há Pokémon do tipo {tipo} neste jogo.")
        return
    vida = pedir_inteiro("Vida: ")
    ataque = pedir_inteiro("Ataque: ")
    if tipo == "Fogo":
        pokemon = PokemonFogo(nome, vida, ataque)
    elif tipo == "Água":
        pokemon = PokemonAgua(nome, vida, ataque)
    else:
        pokemon = PokemonPlanta(nome, vida, ataque, pedir_inteiro("Regeneração: "))
    treinador.capturar(pokemon)
    print(f"{treinador.nome} capturou {pokemon.nome}.")


def main() -> None:
    """Mostra o menu e faz a opção escolhida, até o utilizador escolher sair."""
    # Um ficheiro estragado, ou com uma equipa de sete, chega aqui como uma
    # exceção do jogo: o menu mostra a mensagem e não arranca.
    try:
        treinador = treinador_inicial()
    except ErroDoGinasio as erro:
        print(f"Não foi possível carregar a equipa: {erro}")
        return
    ginasio = criar_ginasio()
    while True:
        print(OPCOES)
        opcao = input("Escolhe uma opção: ").strip()
        # Cada opção chama um método das classes; uma recusa do jogo chega aqui
        # como exceção, e o menu só tem de mostrar a mensagem.
        try:
            if opcao == "1":
                mostrar_equipa(treinador)
            elif opcao == "2":
                capturar(treinador)
            elif opcao == "3":
                ginasio.combater(treinador)
                print(ginasio.combates[-1].resumo())
            elif opcao == "4":
                treinador.curar_equipa()
                print("A equipa está curada.")
            elif opcao == "5":
                guardar_treinador(treinador, FICHEIRO_DA_EQUIPA)
                print(f"Equipa guardada em {FICHEIRO_DA_EQUIPA}.")
            elif opcao == "0":
                print("Até à próxima!")
                return
            else:
                print("Opção desconhecida.")
        except ErroDoGinasio as erro:
            print(f"Recusado: {erro}")


if __name__ == "__main__":
    main()
