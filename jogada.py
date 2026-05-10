from helpers import captura_valida
from helpers import caminho_livre 

def ler_jogada(jogada: str):
    dict_linhas = {'a':0,'b':1,'c':2,'d':3,'e':4,'f':5,'g':6,'h':7}
    comeco, fim = jogada.split()

    l1 = 8 - int(comeco[1])
    c1 = dict_linhas[comeco[0]]
    l2 = 8 - int(fim[1])
    c2 = dict_linhas[fim[0]]

    return l1, c1, l2, c2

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

    if dl > 1 or dc > 1:
        return False

    return captura_valida(peca, destino)

def fazer_movimento(estado, l1, c1, l2, c2):
    tabul = estado["tabuleiro"]
    peca = tabul[l1][c1]
    direcao = -1 if peca.isupper() else 1

    # en passant
    if peca.lower() == "p":
        if c1 != c2 and tabul[l2][c2] == ".":
            tabul[l1][c2] = "."

    # Essa ordem eh necessaria
    # Se fosse ao contrario, a peca viraria um ponto antes do 
    # de poder ser mudada de lugar 
    tabul[l2][c2] = peca 
    tabul[l1][c1] = "."

    # promocao do peao
    if peca == "P" and l2 == 0:
        tabul[l2][c2] = "Q"

    if peca == "p" and l2 == 7:
        tabul[l2][c2] = "q"

    estado["ultimo_movimento"] = {
        "peca": peca,
        "de": (l1, c1),
        "para": (l2, c2)
    }

    estado["en_passant_alvo"] = None # reset do en passant

    # peao moveu 2 casas?
    if peca.lower() == "p" and abs(l2 - l1) == 2:
        estado["en_passant_alvo"] = (l1 + direcao, c1)
    
    estado["turno"] = "preto" if estado["turno"] == "branco" else "branco"
