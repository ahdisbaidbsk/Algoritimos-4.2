def decimal_para_binario():
    q = int(input("Digite um número decimal: "))
    if q == 0:
        result = "0"
    else:
        result = ""
        while q > 0:
            r = q % 2
            result = str(r) + result
            q //= 2
    print(f"O valor de result é {result}")

if __name__ == "__main__":
    decimal_para_binario()
