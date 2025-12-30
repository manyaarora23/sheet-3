n = int(input())
A = list(map(int, input().split()))
operations = 0
while True:
    all_even = True
    for x in A:
        if x % 2 != 0:
            all_even = False
            break
    if not all_even:
        break
    A = [x // 2 for x in A]
    operations += 1

print(operations)
