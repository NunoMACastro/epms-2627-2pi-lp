"""API do ginásio com a FastAPI: a terceira interface do pacote pokedex.

Como o menu e a janela, a API não tem regras do jogo: cada rota recebe um pedido
HTTP, chama os métodos das classes do pacote e devolve a resposta em JSON. Uma
recusa do jogo chega como exceção, e a rota transforma-a num código de estado
HTTP, com a mensagem. O treinador e o ginásio vivem em memória: quando o
servidor para, os combates perdem-se.

Corre-se, a partir da pasta do projeto, com:

    python -m uvicorn pokedex.api:app --reload

e a documentação das rotas abre-se no browser, em http://127.0.0.1:8000/docs.
"""

from dataclasses import asdict
from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .erros import EquipaCheia, SemPokemonComVida
from .menu import criar_ash, criar_ginasio
from .persistencia import pokemon_para_dicionario
from .pokemon import ATAQUE_MAXIMO, ATAQUE_MINIMO, VIDA_MAXIMA, PokemonAgua, PokemonFogo, PokemonPlanta


class PokemonNovo(BaseModel):
    """O corpo de um pedido de captura, com a regra de cada campo.

    A FastAPI usa esta classe do Pydantic para verificar o JSON do pedido antes
    de chamar a rota: um campo em falta, um tipo errado ou um valor fora dos
    limites dá 422, e a rota nem chega a correr.
    """

    nome: str = Field(min_length=1, max_length=30)
    tipo: Literal["Fogo", "Água", "Planta"]
    # Os limites da vida e do ataque são as constantes do pokemon.py: se o jogo
    # mudar um limite, a API muda com ele.
    vida: int = Field(ge=1, le=VIDA_MAXIMA)
    ataque: int = Field(ge=ATAQUE_MINIMO, le=ATAQUE_MAXIMO)
    # Só as plantas usam a regeneração; nos outros tipos, fica o 0.
    regeneracao: int = Field(default=0, ge=0, le=50)


def criar_aplicacao() -> FastAPI:
    """Cria a aplicação, com um treinador e um ginásio novos, guardados em memória.

    Cada chamada cria uma aplicação nova, com o seu próprio treinador: os
    testes usam-na para cada um começar do mesmo estado.
    """
    app = FastAPI(title="Pokédex do ginásio de Cerulean")
    treinador = criar_ash()
    ginasio = criar_ginasio()

    @app.get("/equipa")
    def ver_equipa() -> list[dict]:
        """GET /equipa: devolve a equipa do treinador, um objeto por Pokémon."""
        return [pokemon_para_dicionario(pokemon) for pokemon in treinador]

    @app.post("/equipa", status_code=201)
    def capturar(novo: PokemonNovo) -> dict:
        """POST /equipa: captura o Pokémon do corpo do pedido, ou responde 409 com a equipa cheia."""
        if novo.tipo == "Planta":
            pokemon = PokemonPlanta(novo.nome, novo.vida, novo.ataque, novo.regeneracao)
        elif novo.tipo == "Água":
            pokemon = PokemonAgua(novo.nome, novo.vida, novo.ataque)
        else:
            pokemon = PokemonFogo(novo.nome, novo.vida, novo.ataque)
        try:
            treinador.capturar(pokemon)
        except EquipaCheia as erro:
            # O pedido está bem escrito, mas choca com o estado da equipa: 409.
            raise HTTPException(status_code=409, detail=str(erro))
        return pokemon_para_dicionario(pokemon)

    @app.post("/equipa/curar")
    def curar() -> list[dict]:
        """POST /equipa/curar: cura a equipa e devolve-a."""
        treinador.curar_equipa()
        return ver_equipa()

    @app.post("/combates", status_code=201)
    def desafiar() -> dict:
        """POST /combates: o treinador desafia o ginásio; devolve o registo do combate, ou 409."""
        try:
            ginasio.combater(treinador)
        except SemPokemonComVida as erro:
            raise HTTPException(status_code=409, detail=str(erro))
        # O asdict passa a dataclass Combate a dicionário, que a FastAPI escreve em JSON.
        return asdict(ginasio.combates[-1])

    @app.get("/combates")
    def historico() -> list[dict]:
        """GET /combates: devolve o histórico dos combates do ginásio."""
        return [asdict(combate) for combate in ginasio.combates]

    return app


# A aplicação que o uvicorn arranca: python -m uvicorn pokedex.api:app
app = criar_aplicacao()
