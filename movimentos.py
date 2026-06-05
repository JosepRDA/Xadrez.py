from helpers import caminho_livre, captura_valida

def movimento_peao(estado, l1, c1, l2, c2):
    tabuleiro = estado["tabuleiro"]
    peca = tabuleiro[l1][c1]

    direcao = -1 if peca.isupper() else 1
    destino = tabuleiro[l2][c2]
    # movimento de 1 casa
    if c1 == c2:
        if l2 == l1 + direcao and destino == ".":
            return True

        # movimento de 2 casas
        if l2 == l1 + 2 * direcao:
            if (peca.isupper() and l1 == 6) or (peca.islower() and l1 == 1):
                if tabuleiro[l1 + direcao][c1] == "." and destino == ".":
                    return True

    # captura diagonal
    if abs(c2 - c1) == 1 and l2 == l1 + direcao:
        if destino != ".":
            if peca.isupper() and destino.islower():
                return True
            if peca.islower() and destino.isupper():
                return True

    # en passant
    if abs(c2 - c1) == 1 and l2 == l1 + direcao:
        if destino == ".":
            if estado["en_passant_alvo"] == (l2, c2):
                return True

    return False

# falta implementar isso tudo
def movimento_cavalo(estado, l1, c1, l2, c2):
    tabuleiro = estado["tabuleiro"]

    peca = tabuleiro[l1][c1]
    destino = tabuleiro[l2][c2]

    dl = abs(l2 - l1)
    dc = abs(c2 - c1)

    # movimento em L
    if (dl, dc) not in [(2, 1), (1, 2)]:
        return False

    return captura_valida(peca, destino)
    

def movimento_bispo(estado, l1, c1, l2, c2):
    tabuleiro = estado["tabuleiro"]

    peca = tabuleiro[l1][c1]
    destino = tabuleiro[l2][c2]

    dl = abs(l2 - l1)
    dc = abs(c2 - c1)

    # precisa ser igual por causa da estrutura do tabuleiro (composto por quadrados)
    if dl != dc:
        return False

    if not caminho_livre(tabuleiro, l1, c1, l2, c2):
        return False

    return captura_valida(peca, destino)

def movimento_torre(estado, l1, c1, l2, c2):
    tabuleiro = estado["tabuleiro"]

    peca = tabuleiro[l1][c1]
    destino = tabuleiro[l2][c2]

    mesma_linha = l1 == l2
    mesma_coluna = c1 == c2

    if not (mesma_linha or mesma_coluna):
        return False

    if not caminho_livre(tabuleiro, l1, c1, l2, c2):
        return False

    return captura_valida(peca, destino)

# a rainha eh um bispo que tbm se move em linha reta
def movimento_rainha(estado, l1, c1, l2, c2):
    tabuleiro = estado["tabuleiro"]

    peca = tabuleiro[l1][c1]
    destino = tabuleiro[l2][c2]

    # checar pelo movimento reto primeiro
    dl = abs(l2 - l1)
    dc = abs(c2 - c1)
    reto_valido = (c1 == c2) or (l1 == l2)
    diagonal_valida = dl == dc

    if not (reto_valido or diagonal_valida):
        return False

    if not caminho_livre(tabuleiro, l1, c1, l2, c2):
        return False

    return captura_valida(peca, destino)

def movimento_rei(estado, l1, c1, l2, c2):
    tabuleiro = estado["tabuleiro"]

    peca = tabuleiro[l1][c1]
    destino = tabuleiro[l2][c2]

    dl = abs(l2 - l1)
    dc = abs(c2 - c1)

    # tentativa de roque
    if dl == 0 and dc == 2:
        # branco
        if peca == "K":
            # roque pequeno
            if c2 == 6 and estado["roque"]["K"]:
                return caminho_livre(tabuleiro, l1, c1, l2, c2)

            # roque grande
            if c2 == 2 and estado["roque"]["Q"]:
                return caminho_livre(tabuleiro, l1, c1, l2, c2)

        # preto
        if peca == "k":
            # pequeno
            if c2 == 6 and estado["roque"]["k"]:
                return caminho_livre(tabuleiro, l1, c1, l2, c2)

            # grande
            if c2 == 2 and estado["roque"]["q"]:
                return caminho_livre(tabuleiro, l1, c1, l2, c2)

    # movimento normal do rei
    if dl > 1 or dc > 1:
        return False

    return captura_valida(peca, destino)


