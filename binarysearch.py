# Read N and Q
N, Q = map(int, input().split())

# Read array A and convert to set
A = set(map(int, input().split()))

# Process queries
for i in range(Q):
    X = int(input())
    if X in A:
        print("found")
    else:
        print("not found")
