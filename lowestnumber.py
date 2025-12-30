n = int(input())
N = list(map(int , input().split()))
x=min(N)
print(x , N.index(x)+1)