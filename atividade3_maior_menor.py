def maiormenor():
    numero1 = float(input("Digite o primeiro número: "))
    numero2 = float(input("Digite o segundo número: ")) 
    numero3 = float(input("Digite o terceiro número: "))
    

    if numero1 == numero2 == numero3:
        print("todos os numeros são iguais")
    elif numero1 > numero2 > numero3:
        print(f"o maior numero é {numero1} e o menor é {numero3}")
    elif numero2 > numero3:
        print(f"o maior numero é {numero2} e o menor é {numero3}")
    else:
        print(f"o maior numero é {numero3} e o menor é {numero2}")
maiormenor()