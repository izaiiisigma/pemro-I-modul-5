def reverse(n):
    n = str(n)          
    n = n[::-1]        
    return int(n)       
A, B = map(int, input().split())
A = reverse(A)
B = reverse(B)
C = A + B
print(reverse(C))
