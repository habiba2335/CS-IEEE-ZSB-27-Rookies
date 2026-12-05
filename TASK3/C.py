x , y = map(float,input().split())

if x % 5 == 0 and y >= x + 0.5:
    print(f"{y - x - 0.5:.2f}")
else:
    print(f"{y:.2f}")