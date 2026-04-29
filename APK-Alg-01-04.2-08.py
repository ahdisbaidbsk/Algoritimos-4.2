def caesar_cipher(text, shift):
    result = []
    for char in text:
        if 'a' <= char <= 'z':
            base = ord('a')
            offset = ord(char) - base
            result.append(chr((offset + shift) % 26 + base))
        elif 'A' <= char <= 'Z':
            base = ord('A')
            offset = ord(char) - base
            result.append(chr((offset + shift) % 26 + base))
        else:
            result.append(char)
    return ''.join(result)


if __name__ == '__main__':
    mensagem = input('Digite a mensagem: ')
    try:
        deslocamento = int(input('Digite a distância de deslocamento: '))
    except ValueError:
        print('Deslocamento inválido. Use um número inteiro.')
    else:
        print('Resultado:', caesar_cipher(mensagem, deslocamento))
