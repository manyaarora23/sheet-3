n = int(input())
N = list(map(int , input().split()))
N.reverse()
print(*N, end=" ")