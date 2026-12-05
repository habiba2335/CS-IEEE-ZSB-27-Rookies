n , k = map(int,input().split())
r = list(map(int, input().split()))

for i in range(1, len(r), 2):
    if r[i] - 1 > max(r[i - 1], r[i + 1]):
        r[i] -= 1
        k -= 1
        if k == 0:
            break

print(*r) 
