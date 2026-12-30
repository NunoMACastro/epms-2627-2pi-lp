"""Testes da API do ginásio, o código das aulas de Python avançado.

O TestClient da FastAPI faz os pedidos HTTP à aplicação em memória, sem
servidor nem rede, e devolve a resposta, com o código de estado e o JSON. A
fixture cria uma aplicação nova para cada teste, e por isso nenhum teste vê as
capturas ou os combates de outro.
"""

import pytest
from fastapi.testclient import TestClient

from pokedex.api import criar_aplicacao


@pytest.fixture
def cliente():
    """Devolve um cliente de testes ligado a uma aplicação nova."""
    return TestClient(criar_aplicacao())


def test_a_equipa_comeca_com_dois_pokemon(cliente):
    """GET /equipa responde 200 com o Charmander e o Bulbasaur."""
    resposta = cliente.get("/equipa")

    assert resposta.status_code == 200
    assert [pokemon["nome"] for pokemon in resposta.json()] == ["Charmander", "Bulbasaur"]


def test_capturar_um_pokemon_responde_201_e_junta_o_a_equipa(cliente):
    """POST /equipa com um Pokémon certo responde 201, e ele passa a estar na equipa."""
    resposta = cliente.post("/equipa", json={"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45})

    assert resposta.status_code == 201
    assert resposta.json() == {"nome": "Squirtle", "tipo": "Água", "vida": 100, "ataque": 45}
    assert len(cliente.get("/equipa").json()) == 3


def test_um_tipo_que_nao_existe_responde_422(cliente):
    """O Pydantic recusa um tipo fora da lista, e a equipa fica como estava."""
    resposta = cliente.post("/equipa", json={"nome": "Pikachu", "tipo": "Elétrico", "vida": 80, "ataque": 30})

    assert resposta.status_code == 422
    assert len(cliente.get("/equipa").json()) == 2


def test_uma_vida_acima_do_maximo_responde_422(cliente):
    """A vida 151 passa o limite do campo, e o pedido é recusado com 422."""
    resposta = cliente.post("/equipa", json={"nome": "Growlithe", "tipo": "Fogo", "vida": 151, "ataque": 30})

    assert resposta.status_code == 422


def test_a_setima_captura_responde_409(cliente):
    """Com seis Pokémon na equipa, a captura seguinte responde 409, com a mensagem do treinador."""
    for numero in range(4):
        cliente.post("/equipa", json={"nome": f"Vulpix {numero + 1}", "tipo": "Fogo", "vida": 60, "ataque": 20})

    resposta = cliente.post("/equipa", json={"nome": "Ponyta", "tipo": "Fogo", "vida": 60, "ataque": 20})

    assert resposta.status_code == 409
    assert "não pode capturar Ponyta" in resposta.json()["detail"]


def test_um_combate_responde_201_e_fica_no_historico(cliente):
    """POST /combates faz o combate, e GET /combates mostra-o no histórico."""
    resposta = cliente.post("/combates")

    assert resposta.status_code == 201
    assert resposta.json() == {"desafiante": "Ash", "pokemon_desafiante": "Charmander", "vencedor": "Misty"}
    assert cliente.get("/combates").json() == [resposta.json()]


def test_sem_pokemon_com_vida_o_combate_responde_409(cliente):
    """Depois de a Misty ficar sem Pokémon com vida, o combate seguinte responde 409."""
    codigos = [cliente.post("/combates").status_code for _ in range(4)]

    assert codigos == [201, 201, 201, 409]
