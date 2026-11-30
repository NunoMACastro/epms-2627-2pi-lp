"""Testes de guardar e carregar um treinador em JSON, o código das aulas de Python avançado.

O tmp_path é uma fixture do próprio pytest: dá a cada teste uma pasta nova e
vazia, onde ele pode escrever ficheiros sem mexer nos teus.
"""

import json

import pytest

from pokedex.erros import DadosInvalidos, EquipaCheia
from pokedex.ginasio import Treinador
from pokedex.persistencia import carregar_treinador, guardar_treinador
from pokedex.pokemon import Pokemon, PokemonFogo, PokemonPlanta


def test_guardar_e_carregar_devolve_a_mesma_equipa(tmp_path):
    """Um treinador guardado e carregado outra vez tem os mesmos Pokémon, com as mesmas classes."""
    ash = Treinador.com_equipa("Ash", [PokemonFogo("Charmander", 90, 40), PokemonPlanta("Bulbasaur", 110, 25, 20)])
    caminho = tmp_path / "equipa.json"

    guardar_treinador(ash, caminho)
    carregado = carregar_treinador(caminho)

    assert carregado.nome == "Ash"
    assert [type(pokemon) for pokemon in carregado] == [PokemonFogo, PokemonPlanta]
    assert [(p.nome, p.vida, p.ataque) for p in carregado] == [("Charmander", 90, 40), ("Bulbasaur", 110, 25)]
    assert carregado.equipa[1].regeneracao == 20


def test_o_ficheiro_guardado_e_json_com_os_dados(tmp_path):
    """O ficheiro tem o nome do treinador e um dicionário por Pokémon, com o acento do tipo."""
    caminho = tmp_path / "equipa.json"
    guardar_treinador(Treinador.com_equipa("Misty", [Pokemon("Starmie", "Água", 120, 35)]), caminho)

    dados = json.loads(caminho.read_text(encoding="utf-8"))

    assert dados == {"nome": "Misty", "equipa": [{"nome": "Starmie", "tipo": "Água", "vida": 120, "ataque": 35}]}
    assert "Água" in caminho.read_text(encoding="utf-8")


def test_um_ficheiro_que_nao_e_json_e_recusado(tmp_path):
    """Um texto que não é JSON dá DadosInvalidos, e não o erro do módulo json."""
    caminho = tmp_path / "equipa.json"
    caminho.write_text("{ nome: Ash }", encoding="utf-8")

    with pytest.raises(DadosInvalidos):
        carregar_treinador(caminho)


def test_um_pokemon_sem_ataque_e_recusado(tmp_path):
    """Um Pokémon a que falta um campo dá DadosInvalidos."""
    caminho = tmp_path / "equipa.json"
    caminho.write_text('{"nome": "Ash", "equipa": [{"nome": "Pikachu", "tipo": "Elétrico", "vida": 80}]}', encoding="utf-8")

    with pytest.raises(DadosInvalidos):
        carregar_treinador(caminho)


def test_uma_vida_em_texto_e_recusada(tmp_path):
    """A vida "90", entre aspas, é um texto, e não se aceita."""
    caminho = tmp_path / "equipa.json"
    caminho.write_text('{"nome": "Ash", "equipa": [{"nome": "Charmander", "tipo": "Fogo", "vida": "90", "ataque": 40}]}',
                       encoding="utf-8")

    with pytest.raises(DadosInvalidos):
        carregar_treinador(caminho)


def test_uma_equipa_de_sete_no_ficheiro_e_recusada(tmp_path):
    """O ficheiro passa pela captura: sete Pokémon dão EquipaCheia, como no jogo."""
    sete = [{"nome": f"Geodude {n}", "tipo": "Pedra", "vida": 50, "ataque": 20} for n in range(1, 8)]
    caminho = tmp_path / "equipa.json"
    caminho.write_text(json.dumps({"nome": "Brock", "equipa": sete}), encoding="utf-8")

    with pytest.raises(EquipaCheia):
        carregar_treinador(caminho)
