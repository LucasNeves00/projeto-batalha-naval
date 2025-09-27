import random

# Criar tabuleiro vazio
def criar_tabuleiro():
    return [["~"] * 5 for _ in range(5)]

# Mostrar tabuleiro
def mostrar_tabuleiro(tabuleiro):
    for linha in tabuleiro:
        print(" ".join(linha))

# Colocar navios aleatoriamente
def colocar_navios(tabuleiro, quantidade=3):
    navios = []
    while len(navios) < quantidade:
        linha = random.randint(0, 4)
        coluna = random.randint(0, 4)
        if (linha, coluna) not in navios:
            navios.append((linha, coluna))
    return navios

# Jogo principal
def jogar():
    tabuleiro = criar_tabuleiro()
    navios = colocar_navios(tabuleiro)
    tentativas = 10
    acertos = 0

    print("🚢 Bem-vindo ao Batalha Naval!")
    print("Tente encontrar os navios escondidos no tabuleiro 5x5.")
    print("Você tem", tentativas, "tentativas.\n")

    while tentativas > 0 and acertos < len(navios):
        mostrar_tabuleiro(tabuleiro)

        try:
            linha = int(input("Escolha uma linha (0-4): "))
            coluna = int(input("Escolha uma coluna (0-4): "))
        except ValueError:
            print("Digite apenas números!")
            continue

        if (linha, coluna) in navios:
            print("💥 Acertou um navio!\n")
            tabuleiro[linha][coluna] = "X"
            navios.remove((linha, coluna))
            acertos += 1
        else:
            print("🌊 Água...\n")
            tabuleiro[linha][coluna] = "O"

        tentativas -= 1

    # Resultado final
    if acertos == 3:
        print("🎉 Parabéns! Você afundou todos os navios!")
    else:
        print("💀 Fim de jogo! Os navios estavam em:", navios)

# Executar jogo
if __name__ == "__main__":
    jogar()
