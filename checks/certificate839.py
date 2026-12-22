"""Erdos 839. Python 3, integers only. Each row gives k, mask and scores at n mod 6."""
from itertools import product

table = """
2 0 1196 926 946 1216 946 926
2 2 416 664 418 954 0 544
2 4 1272 1188 1208 1292 1208 1188
2 8 1308 836 1058 1328 836 1038
2 10 836 600 446 1010 0 600
2 16 1220 950 998 1328 1058 978
2 18 416 688 418 954 0 544
2 20 1296 740 1208 1020 1208 698
2 32 1196 974 946 1216 998 982
2 34 416 736 418 954 0 544
2 36 1272 1188 1208 1292 1208 1188
2 40 846 836 786 1300 670 1110
2 42 836 600 454 1070 0 600
3 0 244 316 296 224 296 316
3 4 132 132 112 112 112 132
3 8 132 436 184 112 436 204
3 16 220 292 244 112 184 264
3 32 244 244 244 224 244 244
3 36 132 132 112 112 112 132
"""
G = {}
for row in table.strip().splitlines():
    k, m, *values = map(int, row.split())
    if len(values) != 6 or min(values) < 0 or max(values) > {2:1328, 3:436}[k]:
        raise ValueError("score out of bounds")
    G[k, m] = values

# 4 means membership in A. The two lower bits mark pair and triple sums.
def valid(w):
    return all(not (w[i] & w[i+d] & (k-1))
               for k in (2, 3) for d in range(1, k)
               for i in range(len(w)-d))

def mask(positions):
    return sum(1 << (d-1) for d in positions if 1 <= d <= 6)

def weight(w, r):
    # Six times the local excess at a position congruent to r.
    z = 6 * (1149 * (w[0] == 4) - 730)
    a = [j for j, x in enumerate(w) if x == 4]
    for k in (2, 3):
        if w[0] & (k-1):
            m = mask(j for j in range(1, 7) if w[j] & (k-1))
            z += 6 * G[k, m][r]
        if w[0] == 4:
            if len(a) < k:
                cost = min(G[k, 0])
            else:
                s = sum(a[:k])
                m = mask(sum(a[i:i+k])-s for i in range(1, len(a)-k+1))
                cost = G[k, m][(k*r+s) % 6]
            z -= (6//k) * cost
    return z

def check():
    words = [w for w in product(range(5), repeat=7) if valid(w)]
    edges = [((r, w[:6]), ((r+1)%6, w[1:]), weight(w, r))
             for r in range(6) for w in words]
    p = {u: 0 for u, v, z in edges}
    for _ in range(10):
        changed = False
        for u, v, z in edges:
            if p[v] < p[u] + z:
                p[v] = p[u] + z
                changed = True
        if not changed:
            break
    if (len(p), len(edges)) != (18720, 68340) or not 0 <= min(p.values()) <= max(p.values()) <= 7672:
        raise ValueError("size or potential out of bounds")
    if any(p[u] + z > p[v] for u, v, z in edges):
        raise ValueError("certificate failed")
    print("OK", len(p), len(edges), min(p.values()), max(p.values()))

if __name__ == "__main__":
    check()
