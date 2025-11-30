import math
import cmath

inp = input().split()
ab = int(inp[0])
bc = int(inp[1])

comp = complex(bc / 2, ab / 2)
res = cmath.phase(comp) * (180/math.pi)
print(f"{round(res)}{chr(176)}")
