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
