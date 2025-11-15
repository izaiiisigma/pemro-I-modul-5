def maksimal(a, b):
    if a > b:
        return a
    else:
        return b
def minimal(a, b):
    if a < b:
        return a
    else:
        return b
n = int(input())                       
angka = list(map(int, input().split())) 
maks = angka[0]
minim = angka[0]
for nilai in angka[1:]:
    maks = maksimal(maks, nilai)
    minim = minimal(minim, nilai)
print(maks, minim)
