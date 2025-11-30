res = lambda const, r, cnt=0: res(const, r * 10 + const, cnt + 1) if cnt < const else 1 if const == 1 else r
for i in range(1, int(input())): print(res(i, 0))