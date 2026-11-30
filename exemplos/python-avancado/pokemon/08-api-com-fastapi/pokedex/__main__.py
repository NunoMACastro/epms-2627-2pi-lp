"""A demonstração do pacote pokedex: corre com python3 -m pokedex, a partir da pasta do projeto.

Quando se corre um pacote com python3 -m, o Python procura dentro dele um
ficheiro chamado __main__.py e corre-o. É a demonstração que, até ao tema 06,
estava no fim do ginasio.py: dois combates no ginásio de Cerulean, o terceiro
recusado e o histórico.
"""

import logging

from .erros import SemPokemonComVida
from .ginasio import Ginasio, Treinador
from .pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

# Quem configura o logging é o programa principal: nível INFO, com o nível
# e o nome do logger antes de cada mensagem.
logging.basicConfig(level=logging.INFO, format="[%(levelname)s] %(name)s: %(message)s")
misty = Treinador("Misty")
misty.capturar(PokemonAgua("Starmie", 120, 35))
ash = Treinador("Ash")
ash.capturar(PokemonFogo("Charmander", 90, 40))
ash.capturar(PokemonPlanta("Bulbasaur", 110, 25, 20))
cerulean = Ginasio("Cerulean", misty)
cerulean.combater(ash)
cerulean.combater(ash)
# O terceiro desafio já não encontra Pokémon com vida na equipa da Misty:
# o ginásio recusa-o com uma exceção, e é aqui que se decide o que fazer.
try:
    cerulean.combater(ash)
except SemPokemonComVida as erro:
    print(f"\nRecusado: {erro}")
cerulean.mostrar_historico()
# Apagar o ginásio apaga os registos dos combates, que só ele guardava.
# Os treinadores e os seus Pokémon continuam a existir.
del cerulean
print(f"\n{ash.nome} continua com {len(ash.equipa)} Pokémon; {misty.nome} continua com {len(misty.equipa)}.")
