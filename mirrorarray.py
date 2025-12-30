n , m = map(int , input().split())
a = []
for i in range(n):
    row = list(map(int , input().split()))
    a.append(row)

for row in a:
    print(*row[::-1])