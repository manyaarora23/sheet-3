n = int(input())
N = list(map(int, input().split()))

min_index = N.index(min(N))  
max_index = N.index(max(N))  
N[min_index], N[max_index] = N[max_index], N[min_index]

print(*N)
