import os
nome = input("Informe seu nome: ").strip().title()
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
                print("Seu ingresso será enviado por email")
                break
            else:
                print("Você está fora da classificação indicativa")
        case "2":
            if idade >= 12:
                print("Seu ingresso será enviado por email")
                break
            else:
                print("Você está fora da classificação indicativa")
        case "3":
            if idade >= 12:
                print("Seu ingresso será enviado por email")
                break
            else:
                print("Você está fora da classificação indicativa")
        case "4":
            if idade >= 18:
                print("Seu ingresso será enviado por email")
                break
            else:
                print("Você está fora da classificação indicativa")
        case "5":
            if idade >= 10:
                print("Seu ingresso será enviado por email")
                break
            else:
                print("Você está fora da classificação indicativa")
            