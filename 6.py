from collections import defaultdict
from numpy.linalg import solve

c = defaultdict(set) #conns
with open("i/6") as f:
	for l in f:
		l,rs = l.strip().split("-")
		for r in rs.split(","):
			l,r = int(l),int(r)
			c[l].add(r)
			c[r].add(l)
corners = [k for k in c if len(c[k])==2]

g = [[0 for _ in range(41)] for _ in range(41)] #grid
g[0][0] = corners[0]
sx,sy = list(c[corners[0]])
seen = {corners[0],sx,sy}
for x in range(1,40):
	g[x][0] = sx
	sx = [k for k in (c[sx]-seen) if len(c[k])<4][0]
	seen.add(sx)
g[40][0] = sx
for y in range(1,40):
	g[0][y] = sy
	sy = [k for k in (c[sy]-seen) if len(c[k])<4][0]
	seen.add(sy)
g[0][40] = sy
for x in range(1,41):
	for y in range(1,41):
		k = list((c[g[x-1][y]] & c[g[x][y-1]]) - seen)[0]
		seen.add(k)
		g[x][y] = k

print(g[20][20]) #p1

def find(k):
	return [(x,l.index(k)) for x,l in enumerate(g) if k in l][0]

