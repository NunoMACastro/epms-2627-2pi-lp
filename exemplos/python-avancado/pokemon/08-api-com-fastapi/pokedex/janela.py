"""Janela do treinador, com o tkinter: a segunda interface do pacote pokedex.

A janela mostra a equipa numa lista e tem botões que chamam os métodos das
classes do pacote, como as opções do menu. Não tem regras do jogo: quando o
pacote recusa alguma coisa, a janela mostra a mensagem da exceção, por baixo dos
botões. Também não usa ficheiros: começa sempre com a equipa do Ash, e guardar
a equipa em JSON é com o menu.

Corre-se, a partir da pasta do projeto, com python3 -m pokedex.janela.
"""

import tkinter as tk

from .erros import ErroDoGinasio
from .ginasio import Ginasio, Treinador
from .menu import criar_ash, criar_ginasio
from .pokemon import PokemonAgua, PokemonFogo, PokemonPlanta

TIPOS = ["Fogo", "Água", "Planta"]


class JanelaDoTreinador:
    """A janela de um treinador: a lista da equipa, a captura e os botões do jogo."""

    def __init__(self, raiz: tk.Tk, treinador: Treinador, ginasio: Ginasio) -> None:
        """Cria os elementos da janela na raiz e mostra a equipa do treinador."""
        self.treinador = treinador
        self.ginasio = ginasio
        raiz.title(f"Pokédex de {treinador.nome}")

        self.lista = tk.Listbox(raiz, width=45, height=7)
        self.lista.pack(padx=10, pady=10)

        # A captura: um campo para cada dado do Pokémon novo. O StringVar guarda
        # o tipo escolhido no menu de opções.
        formulario = tk.Frame(raiz)
        formulario.pack(padx=10)
        self.campos = {}
        for linha, rotulo in enumerate(["Nome", "Vida", "Ataque", "Regeneração (plantas)"]):
            tk.Label(formulario, text=rotulo).grid(row=linha, column=0, sticky="w")
            campo = tk.Entry(formulario, width=20)
            campo.grid(row=linha, column=1)
            self.campos[rotulo] = campo
        self.tipo = tk.StringVar(value=TIPOS[0])
        tk.OptionMenu(formulario, self.tipo, *TIPOS).grid(row=0, column=2, padx=5)

        # Cada botão recebe o método, sem parênteses: o tkinter chama-o quando
        # se carrega no botão. Com parênteses, o método corria já, ao criar a janela.
        botoes = tk.Frame(raiz)
        botoes.pack(pady=10)
        tk.Button(botoes, text="Capturar", command=self.capturar).pack(side="left")
        tk.Button(botoes, text="Desafiar a Misty", command=self.desafiar).pack(side="left")
        tk.Button(botoes, text="Curar a equipa", command=self.curar).pack(side="left")

        self.mensagem = tk.Label(raiz, text="", wraplength=380)
        self.mensagem.pack(padx=10, pady=(0, 10))
        self.mostrar_equipa()

    def mostrar_equipa(self) -> None:
        """Apaga a lista e volta a escrever uma linha por Pokémon da equipa."""
        self.lista.delete(0, tk.END)
        for pokemon in self.treinador:
            self.lista.insert(tk.END, f"{pokemon.nome} ({pokemon.tipo}), vida {pokemon.vida}")

    def capturar(self) -> None:
        """Cria o Pokémon dos campos e pede ao treinador que o capture."""
        nome = self.campos["Nome"].get().strip()
        tipo = self.tipo.get()
        try:
            vida = int(self.campos["Vida"].get())
            ataque = int(self.campos["Ataque"].get())
            if tipo == "Planta":
                pokemon = PokemonPlanta(nome, vida, ataque, int(self.campos["Regeneração (plantas)"].get()))
            elif tipo == "Água":
                pokemon = PokemonAgua(nome, vida, ataque)
            else:
                pokemon = PokemonFogo(nome, vida, ataque)
            self.treinador.capturar(pokemon)
        except ValueError:
            self.mensagem.config(text="A vida, o ataque e a regeneração são números inteiros.")
            return
        except ErroDoGinasio as erro:
            self.mensagem.config(text=f"Recusado: {erro}")
            return
        self.mensagem.config(text=f"{self.treinador.nome} capturou {pokemon.nome}.")
        self.mostrar_equipa()

    def desafiar(self) -> None:
        """Faz um combate no ginásio e mostra o resultado, ou a recusa."""
        try:
            self.ginasio.combater(self.treinador)
        except ErroDoGinasio as erro:
            self.mensagem.config(text=f"Recusado: {erro}")
            return
        self.mensagem.config(text=self.ginasio.combates[-1].resumo())
        self.mostrar_equipa()

    def curar(self) -> None:
        """Cura a equipa e volta a mostrá-la."""
        self.treinador.curar_equipa()
        self.mensagem.config(text="A equipa está curada.")
        self.mostrar_equipa()


def main() -> None:
    """Abre a janela do treinador e fica à espera dos cliques, até se fechar a janela."""
    raiz = tk.Tk()
    JanelaDoTreinador(raiz, criar_ash(), criar_ginasio())
    # O mainloop fica à espera dos eventos da janela, como os cliques, e só
    # termina quando a janela se fecha.
    raiz.mainloop()


if __name__ == "__main__":
    main()
