N, M = map(int, input().split())
A = [list(input().strip()) for _ in range(N)]
X, Y = map(int, input().split())

# Convert to 0-index
X -= 1
Y -= 1

# All 8 possible neighbor directions
directions = [
    (-1, -1), (-1, 0), (-1, 1),
    ( 0, -1),          ( 0, 1),
    ( 1, -1), ( 1, 0), ( 1, 1)
]

ok = True

for dx, dy in directions:
    nx, ny = X + dx, Y + dy
    if 0 <= nx < N and 0 <= ny < M:      # valid neighbor
        if A[nx][ny] != 'x':
            ok = False
            break

print("yes" if ok else "no")
