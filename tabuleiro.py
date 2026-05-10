from jogada import *

def eh_movimento_valido(estado, l1, c1, l2, c2):
    tabuleiro = estado["tabuleiro"]
    turno = estado["turno"]

    peca = tabuleiro[l1][c1]

    if peca == ".":
        return False

    if turno == "branco" and not peca.isupper():
        return False

    if turno == "preto" and not peca.islower():
        return False

    # dispatcher
    tipo = peca.lower()
    match tipo:
        case "p":
            return movimento_peao(estado, l1, c1, l2, c2)
        case "n":
            return movimento_cavalo(estado, l1, c1, l2, c2)
        case "r":
            return movimento_torre(estado, l1, c1, l2, c2)
        case "b":
            return movimento_bispo(estado, l1, c1, l2, c2)
        case "q":
            return movimento_rainha(estado, l1, c1, l2, c2)
        case "k":
            return movimento_rei(estado, l1, c1, l2, c2)
        case _:
            print("Movimento ainda nao implementado")
            return False

    return True

def print_tabuleiro(estado: dict):
    tabuleiro = estado["tabuleiro"]
    ultimo = estado["ultimo_movimento"]

    RESET = "\033[0m"

    # cores das pecas
    BRANCO = "\033[97m"
    PRETO = "\033[30m"

    # fundos
    BG_CLARO = "\033[48;5;250m"
    BG_ESCURO = "\033[48;5;240m"
    BG_DESTAQUE = "\033[48;5;220m"  # destaque da jogadas em amarelo

    # pecas unicode
    mapa = {
        "P": "♙", "p": "♟",
        "R": "♖", "r": "♜",
        "N": "♘", "n": "♞",
        "B": "♗", "b": "♝",
        "Q": "♕", "q": "♛",
        "K": "♔", "k": "♚",
    }

    print("    a  b  c  d  e  f  g  h")

    for i, linha in enumerate(tabuleiro):
        print(8 - i, end="  ")

        for j, peca in enumerate(linha):
            # fundo padrão
            bg = BG_CLARO if (i + j) % 2 == 0 else BG_ESCURO

            # destaque da última jogada
            if ultimo:
                (l1, c1) = ultimo["de"]
                (l2, c2) = ultimo["para"]

                if (i, j) == (l1, c1) or (i, j) == (l2, c2):
                    bg = BG_DESTAQUE

            if peca == ".":
                simbolo = " "
                cor = ""
            else:
                simbolo = mapa.get(peca, peca)
                cor = BRANCO if peca.isupper() else PRETO

            print(f"{bg}{cor} {simbolo} {RESET}", end="")

        print(f" {8 - i}")

    print("    a  b  c  d  e  f  g  h")
