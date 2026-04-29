n = int(input("Digite um número inteiro (maior ou igual a 2): "))
if n < 2:
    print("Erro: o número deve ser maior ou igual a 2")
else:
    factor = 2
    while factor <= n:
        if n % factor == 0:
            print(factor)
            n = n // factor
        else:
            factor += 1