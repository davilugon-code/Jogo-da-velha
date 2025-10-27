# jogo da velha

tabuleiro = [' ' for _ in range(9)]

def exibir_tabuleiro():
    print()
    print(f"{tabuleiro[0]:^3}|{tabuleiro[1]:^3}|{tabuleiro[2]:^3}")
    print("---|---|---")
    print(f"{tabuleiro[3]:^3}|{tabuleiro[4]:^3}|{tabuleiro[5]:^3}")
    print("---|---|---")
    print(f"{tabuleiro[6]:^3}|{tabuleiro[7]:^3}|{tabuleiro[8]:^3}")
    print()


def jogador(jogador):
    while True:
        try:
            posicao = int(input(f'jogador {jogador}, escolha uma posição entre 1 e 9 : ')) -1
            if posicao < 0 or posicao > 8:
                print("Posição inválida! Escolha um Número entre 1 e 9. ")
            elif tabuleiro[posicao] != ' ' :
                print("Posição já ocpada! Escolha outa posição. ")
            else:
                tabuleiro[posicao] = jogador
                break
        except ValueError:
            print("Entrada inválida! Por favor insira um número entre 1 e 9. ")
            
def verificacao_vitoria(jogador):
    combinacoes = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8], # Linhas
        [0, 3, 6], [1, 4, 7], [2, 5, 8], # Colunas
        [0, 4, 8], [2, 4, 6]             # Diagonais
    ]
    for combinacao in combinacoes:
        if tabuleiro [combinacao[0]] == tabuleiro[combinacao[1]] == tabuleiro[combinacao[2]] == jogador:
            return True
        
    return False

def jogar_jogo():
    jogador_atual = 'X'
    for turno in range(9):
        exibir_tabuleiro()
        jogador(jogador_atual)
        if verificacao_vitoria(jogador_atual):
            exibir_tabuleiro()
            print(f'Joggador {jogador_atual} venceu! ')
            return
        jogador_atual = '0' if jogador_atual == 'X' else 'X'
    exibir_tabuleiro()
    print('Empate!')
    
jogar_jogo()