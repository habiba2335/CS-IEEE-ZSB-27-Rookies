
t = int(input())

for i in range(t):
   n = int(input())
   s = input().strip()

   print(n + len(set(s)))