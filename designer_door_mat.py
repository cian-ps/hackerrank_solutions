inp = input().split()
n = int(inp[0])
m = int(inp[1])

for i in range(1, n, 2):
    s = ".|." * i
    print(s.center(m, "-"))
print("WELCOME".center(m, "-"))
for i in range(2, n ,2):
    s = ".|." * (n-i)
    print(s.center(m, "-"))