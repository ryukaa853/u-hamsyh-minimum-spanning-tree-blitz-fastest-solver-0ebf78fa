# Minimum spanning tree: fast Kruskal (exact big integers).
# Reads /input/<id>.in (or $MAKEFUN_INPUT_DIR), writes /output/<id>.out.
# Parse with C-speed split+map, sort (weight, u, v) tuples, union-find
# with path halving and union by size. Answer -1 when disconnected.
import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
nums = list(map(int, open(os.path.join(inp, name), "rb").read().split()))
n, m = nums[0], nums[1]

if n == 1:
    ans = 0
else:
    # Pack each edge into one int (w << 32 | u << 16 | v; n < 2**16):
    # sorting ints beats sorting tuples, and the loop unpacks with
    # shifts. Order is still (w, u, v), so Kruskal is unchanged.
    pk = [(w << 32) | (u << 16) | v
          for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])]
    pk.sort()
    par = list(range(n))
    sz = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for p in pk:
        a = (p >> 16) & 65535
        while par[a] != a:
            par[a] = par[par[a]]
            a = par[a]
        b = p & 65535
        while par[b] != b:
            par[b] = par[par[b]]
            b = par[b]
        if a != b:
            if sz[a] < sz[b]:
                a, b = b, a
            par[b] = a
            sz[a] += sz[b]
            total += p >> 32
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1

os.makedirs(out, exist_ok=True)
with open(os.path.join(out, name[:-3] + ".out"), "w") as f:
    f.write(str(ans) + "\n")
