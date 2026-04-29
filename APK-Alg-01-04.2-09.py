x = float(input("Digite um número: "))
raiz = x / 2
while abs(raiz * raiz - x) >= 1e-12:
    raiz = (raiz + x / raiz) / 2
print(raiz)