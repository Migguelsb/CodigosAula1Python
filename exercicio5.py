def contagem():
    numero = int(input("digite um numero: "))

    i = numero
    while i >= 0:
        if i > 0 and i % 5 == 0:
            print(f"{i} é divisivel por 5")
        else:
            print(i)
        i -= 1
contagem()



    
    