"""vitoria.py: regista o vencedor de um combate e a medalha dele, numa transação.

Pergunta o número do combate e o do vencedor, e usa o repositorio.py. Uma
recusa da base ou um servidor parado chegam ao utilizador como uma frase, sem
os pormenores internos do erro.
"""

import psycopg

import repositorio


def main():
    """Pede o combate e o vencedor, e regista a vitória, ou diz porque não."""
    repositorio.carregar_env()
    combate_id = int(input("Combate: "))
    vencedor_id = int(input("Vencedor: "))
    try:
        with repositorio.ligar() as ligacao:
            repositorio.registar_vitoria(ligacao, combate_id, vencedor_id)
    except psycopg.errors.ForeignKeyViolation:
        print(f"Não há nenhum treinador com o número {vencedor_id}. Nada mudou.")
        return
    except psycopg.errors.CheckViolation:
        print(f"O treinador {vencedor_id} já tem as oito medalhas. Nada mudou.")
        return
    except psycopg.OperationalError:
        print("Não foi possível ligar à base. Confirma o servidor e o ficheiro .env.")
        return
    print(f"O treinador {vencedor_id} venceu o combate {combate_id} e ganhou uma medalha.")


if __name__ == "__main__":
    main()
