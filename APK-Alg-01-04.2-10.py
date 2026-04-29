palavra = input("Digite uma palavra: ")
eh_palindromo = True
for i in range(len(palavra) // 2):
    if palavra[i] != palavra[-(i + 1)]:
        eh_palindromo = False
        break
if eh_palindromo:
    print("A palavra é um palíndromo.")
else:
    print("A palavra não é um palíndromo.")