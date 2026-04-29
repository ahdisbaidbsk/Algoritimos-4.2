import string

def is_palindrome(phrase):
    cleaned = ''.join(c.lower() for c in phrase if c not in string.punctuation and not c.isspace())
    return cleaned == cleaned[::-1]

phrase = input("Digite uma frase: ")
if is_palindrome(phrase):
    print("É um palíndromo.")
else:
    print("Não é um palíndromo.")