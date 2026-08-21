a, b = map(int, input().split())
tahun=0
while a <= b:
    a *= 3
    b *= 2
    tahun += 1
print(tahun)