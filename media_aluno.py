def media_alunos_legais():
    nota1 = float(input("digite sua nota em matematica: "))
    nota2 = float(input("digite sua nota em Portugues: "))
    nota3 = float(input("digite sua nota em Java: "))

    nota_final = (nota1 + nota2 + nota3) /3

    if nota_final >= 9:
     print(f"sua nota foi: {nota_final} aprovado com destaque")
    elif nota_final >=6 and 8:
       print("aprovado")
    elif nota_final >=5 and 6:
       print("recuperação")
       
    
    else:
        print("reprovado")

media_alunos_legais()

    



