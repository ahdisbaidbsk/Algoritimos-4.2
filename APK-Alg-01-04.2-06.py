def calcular_bit_paridade(bits):
    """
    Calcula o bit de paridade par para uma sequência de 8 bits.
    Retorna 0 se a quantidade de 1s é par, 1 se é ímpar.
    """
    quantidade_uns = bits.count('1')
    return str(quantidade_uns % 2)

def validar_entrada(entrada):
    """
    Valida se a entrada é exatamente 8 caracteres de 0 ou 1.
    Retorna True se válido, False caso contrário.
    """
    if len(entrada) != 8:
        return False
    return all(bit in '01' for bit in entrada)

def main():
    print("=== Calculadora de Bit de Paridade (Paridade Par) ===")
    print("Digite grupos de 8 bits (0s e 1s). Digite uma linha em branco para sair.\n")
    
    while True:
        entrada = input("Digite 8 bits: ")
        
        # Verifica se é linha em branco para sair
        if entrada == "":
            print("Programa finalizado.")
            break
        
        # Valida a entrada
        if not validar_entrada(entrada):
            print("❌ ERRO: Digite exatamente 8 bits (sequência de 0s e 1s).\n")
            continue
        
        # Calcula o bit de paridade
        bit_paridade = calcular_bit_paridade(entrada)
        
        if bit_paridade == "0":
            print(f"✓ Entrada: {entrada} → Bit de paridade: 0 (quantidade de 1s é par)\n")
        else:
            print(f"✓ Entrada: {entrada} → Bit de paridade: 1 (quantidade de 1s é ímpar)\n")

if __name__ == "__main__":
    main()