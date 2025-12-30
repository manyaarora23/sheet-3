t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int , input().split()))
    best = a[0] - 1
    ans = float('inf')
    for j in range(1 , n):
        ans = min(ans , best + a[j] + (j + 1))
        best = min(best , a[j] - (j+1))
    print(ans)