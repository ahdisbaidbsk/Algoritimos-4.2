def main():
    print('Digite números para calcular a média (digite "0" para encerrar o programa)')
    soma = 0.0
    contador = 0

    while True:
        try:
            valor = float(input("Valor: "))
        except ValueError:
            print("Entrada inválida. Digite um número.")
            continue

        if valor == 0.0:
            if contador == 0:
                print("Erro: o primeiro valor não pode ser 0.")
                continue
            break

        soma += valor
        contador += 1

    if contador:
        print(f"A média dos números é: {soma / contador:.2f}")
    else:
        print("Erro: nenhum valor válido foi fornecido.")

main()