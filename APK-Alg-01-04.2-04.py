def distance(x1, y1, x2, y2):
    return ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

def main():
    first_x_str = input("Digite a coordenada x de um ponto: ")
    if first_x_str == "":
        print("O perímetro deste polígono é igual a 0.0")
        return

    first_x = float(first_x_str)
    first_y = float(input("Digite a coordenada y de um ponto: "))
    prev_x, prev_y = first_x, first_y
    perimeter = 0.0

    while True:
        x_str = input("Digite a coordenada x de um ponto (enter para sair): ")
        if x_str == "":
            break
        x = float(x_str)
        y = float(input("Digite a coordenada y de um ponto: "))
        perimeter += distance(prev_x, prev_y, x, y)
        prev_x, prev_y = x, y

    perimeter += distance(prev_x, prev_y, first_x, first_y)
    print(f"O perímetro deste polígono é igual a {perimeter}")


if __name__ == "__main__":
    main()
