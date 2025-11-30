import string

def print_rangoli(size):
    w = (size*2-1) + (size*2-1) - 1
    low = string.ascii_lowercase
    arr = []
    for i in range(size):
        arr.append(low[size-1-i])
        rev = arr[::-1][1:]
        s = "-".join(arr + rev)
        print(s.center(w, "-"))
    for i in range(size-1):
        arr.pop(-1)
        rev = arr[::-1][1:]
        s = "-".join(arr + rev)
        print(s.center(w, "-"))

if __name__ == "__main__":
    n = int(input())
    print_rangoli(n)
