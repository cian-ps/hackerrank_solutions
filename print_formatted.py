def print_formatted(number):
    for i in range(number):
        d = str(i + 1)
        o = oct(i + 1)[2:]
        h = hex(i + 1)[2:].upper()
        b = bin(i + 1)[2:]
        line = ""
        for i in [d, o, h, b]:
            spaces = len(bin(number)[2:]) - len(i)
            line += " " * spaces + i + " "
        print(line)

if __name__ == '__main__':
    n = int(input())
    print_formatted(n)

