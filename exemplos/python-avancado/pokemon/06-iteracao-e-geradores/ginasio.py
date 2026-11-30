"""Ginásio Pokémon: composição e agregação, o código das aulas de Python avançado.

Versão do tema 04: os erros passam a ser exceções próprias, que estão no
ficheiro erros.py, e o ginásio regista os combates com logging. O resto é igual
à versão do tema 03.

Três classes que guardam outros objetos:

- Treinador tem uma equipa de Pokémon. É uma agregação: os Pokémon são
  criados fora do treinador e continuam a existir sem ele.
- Ginasio tem um líder e uma lista de desafiantes, que são treinadores criados
  fora (agregação), e guarda o registo dos seus combates (composição): os
  objetos Combate só são criados pelo ginásio, dentro do método combater,
  e só o ginásio os guarda.
- Combate é o registo de um combate: quem desafiou, com que Pokémon e quem
  venceu.

E três coisas que vieram depois, com as partes 5, 6 e 7 do guia:

- Lider É UM Treinador que escolhe sempre o Pokémon com mais vida. O
  Treinador tem um método de classe, com_equipa, que cria um treinador já com
  a equipa; chamado em Lider, cria um Lider.
- O Ginasio anuncia os seus combates através de um anunciador, que pode ser
  qualquer objeto com o método anunciar(combate). É o duck typing: os
  anunciadores estão no ficheiro anunciadores.py.
- Combate passou a ser uma dataclass: o @dataclass escreve o construtor, a
  forma de mostrar um registo com print e a comparação de registos com ==.

E duas coisas do tema 04, e o que mudou nos temas 02 e 06:

- O Treinador recusa uma captura com a equipa cheia, com a exceção
  EquipaCheia, e o Ginasio recusa um combate sem Pokémon com vida, com a
  exceção SemPokemonComVida. Quem chama decide o que fazer com a recusa.
- O Ginasio regista o que acontece com logging, num logger com o nome do
  ficheiro. Quem configura o logging é o programa principal, e não esta classe.
- No tema 02, o código ficou mais curto sem mudar o que faz, e os testes do
  tema 05 confirmam-no: a lista dos Pokémon com vida faz-se com uma list
  comprehension, a escolha usa o operador condicional, o líder escolhe com
  max e uma lambda, e os métodos ganharam anotações de tipo.
- No tema 06, um treinador percorre-se com for, porque tem o método __iter__,
  e o combate faz-se turno a turno com um gerador, o método turnos, que só
  faz o turno seguinte quando lho pedem.

As classes de Pokémon vêm do ficheiro pokemon.py, e as exceções do ficheiro
erros.py, que têm de estar na mesma pasta que este.
"""

import itertools
import logging
from dataclasses import dataclass
from typing import Iterator, Optional

from erros import EquipaCheia, SemPokemonComVida
from pokemon import Pokemon, PokemonAgua, PokemonFogo, PokemonPlanta

TAMANHO_MAXIMO_DA_EQUIPA = 6

logger = logging.getLogger(__name__)


class Treinador:
    """Um treinador tem uma equipa de Pokémon (agregação)."""

    def __init__(self, nome: str) -> None:
        """Cria um treinador com um nome e a equipa vazia."""
        self.nome = nome
        # AGREGAÇÃO: a equipa começa vazia e recebe Pokémon que já existiam.
        self.equipa: list[Pokemon] = []

    @classmethod
    def com_equipa(cls, nome: str, pokemons: list[Pokemon]) -> "Treinador":
        """Cria um treinador da classe cls, já com os Pokémon da lista na equipa.

        É um construtor alternativo. Em Treinador.com_equipa(...), cls é
        Treinador; em Lider.com_equipa(...), cls é Lider, e o objeto criado
        é um Lider.
        """
        treinador = cls(nome)
        for pokemon in pokemons:
            treinador.capturar(pokemon)
        return treinador

    def capturar(self, pokemon: Pokemon) -> None:
        """Junta à equipa um Pokémon que foi criado fora do treinador.

        Se a equipa já tem TAMANHO_MAXIMO_DA_EQUIPA Pokémon, não junta nada e
        lança EquipaCheia.
        """
        if len(self.equipa) >= TAMANHO_MAXIMO_DA_EQUIPA:
            raise EquipaCheia(f"{self.nome} já tem {TAMANHO_MAXIMO_DA_EQUIPA} Pokémon e não pode capturar {pokemon.nome}.")
        self.equipa.append(pokemon)

    def __iter__(self) -> Iterator[Pokemon]:
        """Devolve um iterador da equipa: é o que deixa escrever for pokemon in treinador."""
        return iter(self.equipa)

    def pokemons_com_vida(self) -> list[Pokemon]:
        """Devolve uma lista nova com os Pokémon da equipa que ainda podem lutar."""
        # O for percorre o próprio treinador, que entrega a equipa pelo __iter__.
        return [pokemon for pokemon in self if pokemon.vida > 0]

    def escolher_pokemon(self) -> Optional[Pokemon]:
        """Devolve o primeiro Pokémon da equipa que ainda pode lutar, ou None."""
        com_vida = self.pokemons_com_vida()
        # Uma lista vazia conta como falso: sem Pokémon com vida, devolve None.
        return com_vida[0] if com_vida else None


class Lider(Treinador):
    """Um Lider É UM Treinador que escolhe sempre o Pokémon com mais vida."""

    def escolher_pokemon(self) -> Optional[Pokemon]:
        """Devolve o Pokémon da equipa com mais vida, ou None se estão todos KO."""
        com_vida = self.pokemons_com_vida()
        # O max compara os Pokémon pelo que a lambda devolve, a vida. Numa lista
        # vazia, o max dá erro: por isso o operador condicional vem primeiro.
        return max(com_vida, key=lambda pokemon: pokemon.vida) if com_vida else None


@dataclass
class Combate:
    """Registo de um combate. Só o ginásio cria registos (composição).

    É uma dataclass: guarda os nomes do desafiante, do seu Pokémon e do
    vencedor, e o @dataclass escreve sozinho o construtor, a forma de o
    mostrar com print e a comparação com ==.
    """

    desafiante: str
    pokemon_desafiante: str
    vencedor: str

    def resumo(self) -> str:
        """Devolve uma linha de texto que descreve o combate."""
        return f"{self.desafiante} com {self.pokemon_desafiante}: venceu {self.vencedor}"


class Ginasio:
    """Um ginásio tem um líder e recebe desafiantes (agregação)
    e guarda o registo dos seus combates (composição)."""

    def __init__(self, cidade: str, lider: Treinador) -> None:
        """Cria um ginásio com a cidade e o líder, e as duas listas vazias."""
        self.cidade = cidade
        self.lider = lider              # AGREGAÇÃO: Treinador criado fora
        self.desafiantes: list[Treinador] = []  # AGREGAÇÃO: existem sem o ginásio
        self.combates: list[Combate] = []       # COMPOSIÇÃO: só o ginásio os cria

    def combater(self, desafiante: Treinador) -> None:
        """Um combate entre o Pokémon escolhido por cada treinador.

        Se um dos dois não tem Pokémon com vida, não há combate: lança
        SemPokemonComVida, e o ginásio fica como estava.
        """
        atacante = desafiante.escolher_pokemon()
        defensor = self.lider.escolher_pokemon()
        if atacante is None or defensor is None:
            logger.warning(f"Combate recusado em {self.cidade}: {desafiante.nome} contra {self.lider.nome}, sem Pokémon com vida.")
            raise SemPokemonComVida(f"Não há combate em {self.cidade}: um dos treinadores não tem Pokémon com vida.")
        if desafiante not in self.desafiantes:
            self.desafiantes.append(desafiante)
        logger.info(f"Combate em {self.cidade}: {desafiante.nome} com {atacante.nome} contra {self.lider.nome} com {defensor.nome}.")
        logger.debug(f"Vida no início: {atacante.nome} {atacante.vida}, {defensor.nome} {defensor.vida}.")
        print(f"\n=== {desafiante.nome} desafia {self.lider.nome} no ginásio de {self.cidade} ===")
        # O for pede os turnos ao gerador, um de cada vez, até ele acabar.
        # Cada turno já fez o seu ataque: aqui não há mais nada a fazer.
        for _turno in self.turnos(atacante, defensor):
            pass
        vencedor = desafiante if defensor.vida == 0 else self.lider
        # O registo nasce aqui dentro: é o ginásio que o cria e o guarda.
        self.combates.append(Combate(desafiante.nome, atacante.nome, vencedor.nome))
        logger.info(f"Fim do combate em {self.cidade}: venceu {vencedor.nome}.")

    def turnos(self, atacante: Pokemon, defensor: Pokemon) -> Iterator[tuple[int, Pokemon, Pokemon]]:
        """Gerador: faz o combate um turno de cada vez, a começar pelo atacante.

        Em cada turno, um Pokémon ataca o outro, e o gerador entrega um tuplo
        (número do turno, quem atacou, quem foi atacado). Acaba quando o
        atacado fica KO. Criar o gerador não faz nenhum ataque: cada turno só
        acontece quando alguém pede o seguinte, com next ou com um for.
        """
        # O itertools.count(1) conta 1, 2, 3, ... sem fim: é o return que para.
        for numero in itertools.count(1):
            # Nos turnos ímpares ataca o atacante; nos pares, o defensor.
            quem, alvo = (atacante, defensor) if numero % 2 == 1 else (defensor, atacante)
            quem.atacar(alvo)
            yield numero, quem, alvo
            if alvo.vida == 0:
                return

    def mostrar_historico(self) -> None:
        """Mostra o resumo de todos os combates deste ginásio."""
        print(f"\nHistórico do ginásio de {self.cidade}:")
        for combate in self.combates:
            print(" -", combate.resumo())

    def anunciar_combates(self, anunciador) -> None:
        """Entrega cada combate ao anunciador, para ele o anunciar.

        O anunciador pode ser um objeto de qualquer classe, desde que tenha o
        método anunciar(combate). O ginásio não quer saber de que classe é.
        """
        for combate in self.combates:
            anunciador.anunciar(combate)


if __name__ == "__main__":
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
