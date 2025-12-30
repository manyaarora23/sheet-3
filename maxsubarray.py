t = int(input())
for i in range(t):
    n = int(input())
    a = list(map(int , input().split()))
    result = []
    for j in range(n):
        max_val = a[j]
        for x in range(j , n):
            max_val = max(max_val , a[x])
            result.append(max_val)
    print(*result)