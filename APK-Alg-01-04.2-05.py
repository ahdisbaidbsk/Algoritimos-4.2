total = 0.0

while True:
    entrada = input("Digite a idade (ou deixe em branco para sair): ")
    
    if entrada == "":
        break
    
    idade = int(entrada)
    
    if idade <= 2:
        preco = 0.0
    elif 3 <= idade <= 12:
        preco = 14.0
    elif idade >= 65:
        preco = 18.0
    else:
        preco = 23.0
    
    total += preco

print(f"Preço total das entradas: R$ {total:.2f}")
