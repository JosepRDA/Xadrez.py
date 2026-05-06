
def ler_jogada(jogada: str):
    dict_linhas = {'a':0,'b':1,'c':2,'d':3,'e':4,'f':5,'g':6,'h':7}
    comeco, fim = jogada.split()

    l1 = 8 - int(comeco[1])
    c1 = dict_linhas[comeco[0]]
    l2 = 8 - int(fim[1])
    c2 = dict_linhas[fim[0]]

    return l1, c1, l2, c2

def proximo_turno(turno: str):
    return "preto" if turno == "branco" else "branco"

def movimento_peao(estado, l1, c1, l2, c2):
    tabuleiro = estado["tabuleiro"]
    peca = tabuleiro[l1][c1]

    direcao = -1 if peca.isupper() else 1
    destino = tabuleiro[l2][c2]
    # movimento de 1 casa
    if c1 == c2:
        if l2 == l1 + direcao and destino == ".":
            return True

        # movimento de 2 casas (inicial)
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

    return False

def fazer_movimento(estado, l1, c1, l2, c2):
    tabul = estado["tabuleiro"]
    peca = tabul[l1][c1]
    
    tabul[l2][c2] = peca 
    tabul[l1][c1] = "."

    estado["ultimo_movimento"] = {
        "peca": peca,
        "de": (l1, c1),
        "para": (l2, c2)
    }

    estado["turno"] = "preto" if estado["turno"] == "branco" else "branco"
