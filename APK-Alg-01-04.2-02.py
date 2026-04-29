precos_originais = [4.95, 9.95, 14.95, 19.95, 24.95]
desconto_percentual = 60

print("=" * 65)
print(f"{'Preço Original':^20} {'Valor Desconto':^20} {'Preço Final':^20}")
print("=" * 65)

for preco in precos_originais:
    valor_desconto = preco * (desconto_percentual / 100)
    preco_final = preco - valor_desconto
    print(f"R$ {preco:>17.2f} R$ {valor_desconto:>17.2f} R$ {preco_final:>17.2f}")

print("=" * 65)
