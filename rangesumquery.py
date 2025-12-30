# Read N and Q
N, Q = map(int, input().split())

# Read array
A = list(map(int, input().split()))

# Build prefix sum (1-indexed)
P = [0] * (N + 1)
for i in range(1, N + 1):
    P[i] = P[i - 1] + A[i - 1]

# Process queries
for _ in range(Q):
    L, R = map(int, input().split())
    print(P[R] - P[L - 1])
