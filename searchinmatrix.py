N, M = map(int, input().split())
matrix = []
for i in range(N):
    matrix.append(list(map(int, input().split())))
X = int(input())
found = False
for row in matrix:
    if X in row:
        found = True
        break
if found:
    print("will not take number")
else:
    print("will take number")
