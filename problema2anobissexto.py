def ano_bissexto():
    
    ano = float(input("digite o seu ano: "))
    if ano % 400 == 0:
        print("é ano bissexto")
    elif ano  %100 == 0 and ano % 400 != 0:
        print("não é ano bissexto.")
    elif ano  % 4 == 0 and ano % 100 != 0:
            print("é ano bissexto.")
    else:
        print("nao é bissextos")

ano_bissexto()
    
    
