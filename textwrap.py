def wrap(string, max_width):
    l = [i for i in string]
    for i in range(max_width, len(l) + max_width + 1, max_width + 1):
        l.insert(i, "\n")
    return "".join(l)

if __name__ == '__main__':
    string, max_width = input(), int(input())
    result = wrap(string, max_width)
    print(result)