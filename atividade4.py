def numero_inteiro():
    numero = float(input("Digite o numero para ver: "))
    intervalo = numero >= 10 and numero <= 50
    par = numero % 2 == 0
    tudo = intervalo and par 

    print("esta no intervalo", intervalo)
    print("ele é par", par)
    print("ele atende todos os requisitos", tudo)
    
numero_inteiro()
