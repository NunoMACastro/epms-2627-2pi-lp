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
    if not treinadores:
        print(f"Ninguém tem um {especie}.")
        return
    for (nome,) in treinadores:
        print(f"{nome} tem um {especie}.")


if __name__ == "__main__":
    main()
