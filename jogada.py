from helpers import captura_valida, caminho_livre 
from xeque import rei_em_xeque

def ler_jogada(jogada: str):
    dict_linhas = {'a':0,'b':1,'c':2,'d':3,'e':4,'f':5,'g':6,'h':7}
    comeco, fim = jogada.split()

    l1 = 8 - int(comeco[1])
    c1 = dict_linhas[comeco[0]]
    l2 = 8 - int(fim[1])
    c2 = dict_linhas[fim[0]]

    return l1, c1, l2, c2


def fazer_movimento(estado, l1, c1, l2, c2):
    tabul = estado["tabuleiro"]
    peca = tabul[l1][c1]
    direcao = -1 if peca.isupper() else 1

    # en passant
    if peca.lower() == "p":
        if c1 != c2 and tabul[l2][c2] == ".":
            tabul[l1][c2] = "."

    # roque
    if peca.lower() == "k" and abs(c2 - c1) == 2:

        # roque pequeno
        if c2 == 6:
            torre = tabul[l1][7]

            tabul[l1][5] = torre
            tabul[l1][7] = "."

        # roque grande
        elif c2 == 2:
            torre = tabul[l1][0]

            tabul[l1][3] = torre
            tabul[l1][0] = "."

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

    if rei_em_xeque(estado, "branco"):
        print("Rei branco em xeque")
        input("")

    if rei_em_xeque(estado, "preto"):
        print("Rei preto em xeque")
        input("")

    estado["en_passant_alvo"] = None # reset do en passant

    # peao moveu 2 casas?
    if peca.lower() == "p" and abs(l2 - l1) == 2:
        estado["en_passant_alvo"] = (l1 + direcao, c1)

    preparar_roque(estado, l1, c1)

    # troca turno
    estado["turno"] = (
        "preto"
        if estado["turno"] == "branco"
        else "branco"
    )

# escrevi essa funcao separada pra que n ficasse com muito boilerplate no fazer_movimento
def preparar_roque(estado, l1, c1):
    tabul = estado["tabuleiro"]
    peca = tabul[l1][c1]
     # rei branco
    if peca == "K":
        estado["roque"]["K"] = False
        estado["roque"]["Q"] = False

    # rei preto
    if peca == "k":
        estado["roque"]["k"] = False
        estado["roque"]["q"] = False

    # torre branca esquerda
    if peca == "R" and (l1, c1) == (7, 0):
        estado["roque"]["Q"] = False

    # torre branca direita
    if peca == "R" and (l1, c1) == (7, 7):
        estado["roque"]["K"] = False

    # torre preta esquerda
    if peca == "r" and (l1, c1) == (0, 0):
        estado["roque"]["q"] = False

    # torre preta direita
    if peca == "r" and (l1, c1) == (0, 7):
        estado["roque"]["k"] = False

