#O Desafio: Crie um programa de terminal que gerencia os assentos
#de um pequeno ônibus com 10 lugares.
total_de_assentos=10
assentos=[False]*total_de_assentos
while True:
    print("\n=== Controle de assentos do onibus ===")
    print("1-Mapa de assentos")
    print("2-Reservar um assento")
    print("3-Assentos livres")
    print("4-Sair")
#op 1
    opcao=input("Escolha uma opção")
    if opcao=="1":
        print("\n--- Mapa Atual ---")
        for i in range(len(assentos)):
            if assentos[i]:
                status= "Ocupado"
            else:
                status= "Livre"
            print(f"Assento[{i+1}]:{status}")

#op 2
    elif opcao=="2":
        try:
            numero=int(input("Escolha um número de 1 a 10:"))
            indice=numero-1
            if indice < 0 or indice >= len(assentos):
                print("Número de assento invalido! escolha entre 1 e 10.")
            elif assentos[indice]==True:
                print("O assento já está ocupado")
            else:
                assentos[indice]=True
                print(f"O assento {numero} foi reservado")
        except ValueError:
            print('ERRO!')
#op 3
    elif opcao=="3":
        livres=0
        for ocupado in assentos:
            if not ocupado:
                livres+=1
        print(f"\nExistem {livres} assentos livres.")
    elif opcao == "4":
        print("Fim de programa")
        break
    else:
        print("opção invalida")
    
