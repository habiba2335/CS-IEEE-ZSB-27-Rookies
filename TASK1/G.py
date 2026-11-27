
H,W = map(int,input().split())

r = []
c = []

for i in range(H):
   l = input().strip()

   for j in range(W):
      if l[j] == "o":
       r.append(i)
       c.append(j)

print (abs(r[0]-r[1])+ abs(c[0]-c[1]))