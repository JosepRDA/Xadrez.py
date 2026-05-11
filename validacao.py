from movimentos import *
from xeque import * 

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

def existe_movimento_legal(estado, cor):
    tabuleiro = estado["tabuleiro"]

    for l1 in range(8):
        for c1 in range(8):

            peca = tabuleiro[l1][c1]

            if peca == ".":
                continue

            # peça da cor correta?
            if cor == "branco" and not peca.isupper():
                continue

            if cor == "preto" and not peca.islower():
                continue

            # tenta todos os destinos
            for l2 in range(8):
                for c2 in range(8):

                    if eh_movimento_valido(
                        estado,
                        l1,
                        c1,
                        l2,
                        c2
                    ):
                        return True

    return False

def xeque_mate(estado, cor):
    return (
        rei_em_xeque(estado, cor)
        and not existe_movimento_legal(estado, cor)
    )

def afogamento(estado, cor):
    return (
        not rei_em_xeque(estado, cor)
        and not existe_movimento_legal(estado, cor)
    )
