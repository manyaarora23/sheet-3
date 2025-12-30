n = int(input())
N = list(map(int , input().split()))
N.sort()
print(*N , end=" ")