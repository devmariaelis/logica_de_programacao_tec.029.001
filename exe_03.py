import os
import time
idade = int(input("Informe sua idade: "))

while True:
    
    os.system('cls')

    print("1 - Amanhecer na colheita - Sala 01 - Classificação Indicativa: 16 anos.")
    print("2 - Eu sou o Hocky - Sala 02 - Classificação Indicativa: 12 anos.")
    print("3 - Entrando numa grande fria - Sala 03 - Classificação Indicativa: 12 anos.")
    print("4 - Verão da lata - Sala 04 - Classificação Indicativa: 18 anos.")
    print("5 - Se eu fosse você 3 - Sala 05 - Classificação Indicativa: 10 anos.")
    opcao = input("Opção desejada: ").strip()

    match opcao:
        case "1":
            if idade >= 16:
                print("Filme: Amnhecer na Colheita")
                print("Sala: 01")
                print("Nº 121314")
                break
            else:
                print("Você está fora da classificação indicativa")
                time.sleep(3)
        case "2":
            if idade >= 12:
                print("Filme: Eu sou o Hocky")
                print("Sala: 02")
                print("Nº 151617")
                break
            else:
                print("Você está fora da classificação indicativa")
                time.sleep(3)
        case "3":
            if idade >= 12:
                print("Filme: Entrando numa grande fria")
                print("Sala: 03")
                print("Nº 181920")
                break
            else:
                print("Você está fora da classificação indicativa")
                time.sleep(3)
        case "4":
            if idade >= 18:
               print("Filme: Verão da lata")
               print("Sala: 04")
               print("Nº 212223")
               break
            else:
                print("Você está fora da classificação indicativa")
                time.sleep(3)
        case "5":
            if idade >= 10:
                print("Filme: Se eu fosse você 3")
                print("Sala: 05")
                print("Nº 242526")
                break
            else:
                print("Você está fora da classificação indicativa.")
                time.sleep(3)
        case _:
            print("Opção inválida.")
            time.sleep(3)