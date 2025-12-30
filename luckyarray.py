
n = int(input())
N = list(map(int, input().split()))
min_val = min(N)
count_min = N.count(min_val)

if count_min % 2 == 1:
    print("Lucky")
else : 
    print("Unlucky")