#tentativa de percorrer um tabuleiro de batalha naval
tamanho= 5
tabuleiro=[["~" for i in range(tamanho)] for j in range(tamanho)]

#False= agua, True= navio
navios=[[False for i in range(tamanho)] for j in range(tamanho)]
navios[1][4] = True
navios[2][4] = True
navios[1][2] = True

acertos=0
total_navios=3

while acertos < total_navios:
    print("\n--- MAR ---")
    for linha in range(tamanho):
        for coluna in range(tamanho):
            print(tabuleiro[linha][coluna], end=" ")
        print()

    try:
        linha = int(input("Digite a linha (1-5): "))
        coluna = int(input("Digite a coluna (1-5): "))
        
        if linha < 1 or linha > tamanho or coluna < 1 or coluna > tamanho:
            print("Coordenadas inválidas. Tente novamente.")
            continue

        if navios[linha-1][coluna-1]:
            print("Acertou!")
            tabuleiro[linha-1][coluna-1] = "X"
            acertos += 1
        else:
            print("Água!")
            tabuleiro[linha-1][coluna-1] = "O"
    except ValueError:
        print("Entrada inválida. Por favor, digite números inteiros.")
