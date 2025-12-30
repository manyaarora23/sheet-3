n = int(input())
N = list(map(int , input().split()))
for i in N:
    if i>=1:
        print(1 , end=" ")
    elif i<0:
        print(2 , end=" ")
    else:
        print(0 , end=" ")