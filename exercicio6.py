def soma_multiplos():
    limite = int(input("escolha um numero inteiro maior ou igual a 1: "))
    divisor  = int(input("ponha o divisor: "))

    soma = 0

    for i in range(1, limite + 1):
     if i % divisor == 0:
        print (i, end=" + ")
        soma += i

    print("=", soma)

soma_multiplos()