from jogada import *
from helpers import *
from movimentos import *
from xeque import movimento_deixa_rei_em_xeque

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
    valido = False
    match tipo:
        case "p":
            valido = movimento_peao(estado, l1, c1, l2, c2)
        case "n":
            valido = movimento_cavalo(estado, l1, c1, l2, c2)
        case "r":
            valido = movimento_torre(estado, l1, c1, l2, c2)
        case "b":
            valido = movimento_bispo(estado, l1, c1, l2, c2)
        case "q":
            valido = movimento_rainha(estado, l1, c1, l2, c2)
        case "k":
            valido = movimento_rei(estado, l1, c1, l2, c2)
        case _:
            print("Movimento ainda nao implementado")
            return False

    if not valido:
        return False

    if movimento_deixa_rei_em_xeque(estado, l1, c1, l2, c2):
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
