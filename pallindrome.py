n = int(input())
N = list(map(int , input().split()))
if N == N[::-1]:
    print("YES")
else:
    print("NO")