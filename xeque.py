import copy
from movimentos import * 
from helpers import *

def encontrar_rei(tabuleiro, cor):
    alvo = "K" if cor == "branco" else "k"

    for l in range(8):
        for c in range(8):
            if tabuleiro[l][c] == alvo:
                return (l, c)

    return None

def ataque_valido(estado, l1, c1, l2, c2):
    tabuleiro = estado["tabuleiro"]

    peca = tabuleiro[l1][c1]
    tipo = peca.lower()
    match tipo:
        case "p":
            direcao = -1 if peca.isupper() else 1

            return (
                abs(c2 - c1) == 1
                and l2 == l1 + direcao
            )

        case "n":
            return movimento_cavalo(estado, l1, c1, l2, c2)
        case "b":
            return movimento_bispo(estado, l1, c1, l2, c2)
        case "r":
            return movimento_torre(estado, l1, c1, l2, c2)
        case "q":
            return movimento_rainha(estado, l1, c1, l2, c2)
        case "k":
            return movimento_rei(estado, l1, c1, l2, c2)

    return False

# pra testar se alguma peca pode capturar o rei
def rei_em_xeque(estado, cor):
    tabuleiro = estado["tabuleiro"]

    rei_l, rei_c = encontrar_rei(tabuleiro, cor)

    for l in range(8):
        for c in range(8):

            peca = tabuleiro[l][c]

            if peca == ".":
                continue

            # peças inimigas
            if cor == "branco" and peca.islower():

                if ataque_valido(estado, l, c, rei_l, rei_c):
                    return True

            elif cor == "preto" and peca.isupper():

                if ataque_valido(estado, l, c, rei_l, rei_c):
                    return True

    return False


# Essa funca simula o movimento que deixaria o rei em xeque
# o primeiro passo eh criar uma copia do estado e fazer uma simulacao num local separado
# pq se fosse fazer essa simulacao com o estado original, ia quebrar o jogo
def movimento_deixa_rei_em_xeque(estado, l1, c1, l2, c2):
    copia = copy.deepcopy(estado)

    tabul = copia["tabuleiro"]

    peca = tabul[l1][c1]

    # faz movimento temporário
    tabul[l2][c2] = peca
    tabul[l1][c1] = "."

    cor = "branco" if peca.isupper() else "preto"

    return rei_em_xeque(copia, cor)



