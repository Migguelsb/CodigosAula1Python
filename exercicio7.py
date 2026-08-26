def fatorial():
    numero = int(input("digite um numero inteiro maior que 0: "))
    fatorial = 1

    for i in range(1, numero + 1):
        fatorial *= i
    print(fatorial)
fatorial()

