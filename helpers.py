import copy

def captura_valida(peca, destino):
    # casa vazia
    if destino == ".":
        return True

    # branco captura preto
    if peca.isupper() and destino.islower():
        return True

    # preto captura branco
    if peca.islower() and destino.isupper():
        return True

    return False

# funcao que vai servir pro bispo, rainha e torre
def caminho_livre(tabuleiro, l1, c1, l2, c2):
    dl = l2 - l1
    dc = c2 - c1

    passo_l = 0 if dl == 0 else dl // abs(dl)
    passo_c = 0 if dc == 0 else dc // abs(dc)

    atual_l = l1 + passo_l
    atual_c = c1 + passo_c

    while (atual_l, atual_c) != (l2, c2):
        if tabuleiro[atual_l][atual_c] != ".":
            return False

        atual_l += passo_l
        atual_c += passo_c

    return True

def limpar_tela():
    print("\033[H\033[J", end="")


