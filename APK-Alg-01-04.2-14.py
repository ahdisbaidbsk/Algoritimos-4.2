binario = input("Digite um número binário: ")

decimal = 0

for i, digito in enumerate(reversed(binario)):
    decimal += int(digito) * (2 ** i)

print(f"O número decimal equivalente é: {decimal}")