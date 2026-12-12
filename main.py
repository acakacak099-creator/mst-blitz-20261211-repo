import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
with open(os.path.join(inp, name), "rb") as f:
    nums = list(map(int, f.read().split()))
n, m = nums[0], nums[1]

if n == 1:
    ans = 0
elif m < n - 1:
    ans = -1
else:
    rest = nums[2:]
    # pack each edge into one int (w | u | v; u, v < 50000 < 2**16)
    # so the sort compares plain ints instead of tuples
    edges = [(w << 32) | (u << 16) | v
             for w, u, v in zip(rest[2::3], rest[0::3], rest[1::3])]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        # find u with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1

os.makedirs(out, exist_ok=True)
path = os.path.join(out, name[:-3] + ".out")
with open(path, "w") as f:
    f.write(str(ans) + "\n")
os.chmod(path, 0o644)
