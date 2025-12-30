n = int(input())
N = list(map(int , input().split()))
x = int(input())
if x in N:
    print(N.index(x))
else : 
    print(-1)