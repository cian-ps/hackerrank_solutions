import re

# Complete the solve function below.
def solve(s):
    s = f" {s}"
    first = [i for i in re.findall(r"\s\w", s)]
    for i in first:
        s = s.replace(i, i.upper())
    return s[1:]

if __name__ == '__main__':
    s = input()
    result = solve(s)
    print(result)
