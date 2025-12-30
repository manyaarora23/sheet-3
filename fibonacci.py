n = int(input())

# Direct base cases
if n == 1:
    print(0)
elif n == 2:
    print(1)
else:
    a, b = 0, 1   # fib(1), fib(2)
    for i in range(3, n + 1):
        a, b = b, a + b
    print(b)

