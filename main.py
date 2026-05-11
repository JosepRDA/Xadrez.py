from tabuleiro import *
from jogada import *
from helpers import limpar_tela
from xeque import *
from validacao import *

# minusculo: preto; maiusculo: branco; .: vazio
tabul = [
    ["r","n","b","q","k","b","n","r"],
    ["p","p","p","p","p","p","p","p"],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    [".",".",".",".",".",".",".","."],
    ["P","P","P","P","P","P","P","P"],
    ["R","N","B","Q","K","B","N","R"],
]

# uma variavel que guarda tudo do codigo
estado = {
    "tabuleiro": tabul,
    "turno": "branco",
    "ultimo_movimento": None, # necessario para implementar en passant
    "en_passant_alvo": None, # o ultimo peao a dar dois passos
    "pontuacao_branco": 0,
    "pontuacao_preto": 0,
    "roque": {
        "K": True,
        "Q": True,
        "k": True,
        "q": True,
    }
}

# loop principal
while True:
    try:
        limpar_tela()
        print_tabuleiro(estado)
        print(f"turno: {estado['turno']}")

        jogada = input("Jogada: ")
        l1, c1, l2, c2 = ler_jogada(jogada)
        if eh_movimento_valido(estado, l1, c1, l2, c2):
            fazer_movimento(estado, l1, c1, l2, c2)

            turno = estado["turno"]
            if xeque_mate(estado, turno):
                print_tabuleiro(estado)
                print(f"Xeque-mate! {turno} perdeu.")
                break

            if afogamento(estado, turno):
                print_tabuleiro(estado)
                print("Afogamento/Empate!")
                break
        else:
            print("Movimento invalido, tente novamente")
            input("Pressione enter para continuar...")
    except KeyboardInterrupt:
        res = input("\n\nDeseja finalizar o jogo?[S/N] ")
        if res == "S" or res == "s":
            print("Finalizando jogo.")
            break
        else:
            print("Ok. continuando.")
    except KeyError:
        print("Essa posicao nao existe")
        input("Pressione enter para continuar...")
        continue
    # TODO: Melhorar essa porra aqui, o tratamento de excecao ta uma bosta fedida
    except IndexError:
        print("Posicao invalida")
        input("Pressione enter para continuar...")
    except ValueError:
        print("Posicao invalida")
        input("Pressione enter para continuar...")

