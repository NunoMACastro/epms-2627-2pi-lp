"""O pacote pokedex: o ginásio Pokémon das aulas de Python avançado, num pacote.

Uma pasta com um __init__.py é um pacote: os ficheiros dela importam-se como
pokedex.ginasio ou pokedex.pokemon. Este ficheiro corre na primeira vez que
alguém importa o pacote, e junta aqui as classes principais, para quem usa o
pacote as importar sem saber em que ficheiro estão:

    from pokedex import Treinador, PokemonFogo
"""

from .erros import DadosInvalidos, EquipaCheia, ErroDoGinasio, SemPokemonComVida
from .ginasio import Combate, Ginasio, Lider, Treinador
from .pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta
