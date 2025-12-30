A, B = map(int, input().split())
S = input()

# Check length
if len(S) != A + B + 1:
    print("No")
else:
    # Check '-' at position A (0-index)
    if S[A] != '-':
        print("No")
    else:
        # Check all other characters are digits
        ok = True
        for i in range(len(S)):
            if i == A:
                continue
            if not S[i].isdigit():
                ok = False
                break
        
        print("Yes" if ok else "No")
