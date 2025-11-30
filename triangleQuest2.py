asc = 0; rev = lambda n, d=0: rev(n//10, d * 10 + n % 10) if n > 0 else d
for i in range(1, int(input()) +1): asc = asc * 10 + i; print(asc * pow(10, i-1) + rev(asc//10))