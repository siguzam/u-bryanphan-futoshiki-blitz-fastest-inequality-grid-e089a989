import os, sys
sys.setrecursionlimit(10000)

def solve(n, grid, cons):
    full = (1 << (n + 1)) - 2  # bits 1..n
    dom = [full] * (n * n)
    for i, v in enumerate(grid):
        if v:
            dom[i] = 1 << v
    # Chain bounds: a cell below a chain of L cells is at least L+1, etc.
    lo = [1] * (n * n)
    hi = [n] * (n * n)
    for _ in range(n):
        for a, b in cons:
            if lo[b] < lo[a] + 1:
                lo[b] = lo[a] + 1
            if hi[a] > hi[b] - 1:
                hi[a] = hi[b] - 1
    for i in range(n * n):
        mask = 0
        for v in range(lo[i], hi[i] + 1):
            mask |= 1 << v
        dom[i] &= mask
    peers = []
    for r in range(n):
        for c in range(n):
            peers.append([r * n + k for k in range(n) if k != c] +
                         [k * n + c for k in range(n) if k != r])
    units = ([[r * n + k for k in range(n)] for r in range(n)] +
             [[k * n + c for k in range(n)] for c in range(n)])

    def propagate(dom):
        changed = True
        while changed:
            changed = False
            for i, d in enumerate(dom):
                if d == 0:
                    return None
                if d & (d - 1) == 0:  # singleton: clear peers
                    for p in peers[i]:
                        if dom[p] & d:
                            if dom[p] == d:
                                return None
                            dom[p] &= ~d
                            changed = True
            for a, b in cons:  # a < b: prune by each other's extremes
                da, db = dom[a], dom[b]
                max_b = db.bit_length() - 1
                min_a = (da & -da).bit_length() - 1
                na = da & ((1 << max_b) - 1)
                nb = db & ~((1 << (min_a + 1)) - 1)
                if na != da:
                    if not na:
                        return None
                    dom[a] = na
                    changed = True
                if nb != db:
                    if not nb:
                        return None
                    dom[b] = nb
                    changed = True
            for unit in units:  # hidden singles
                for v in range(1, n + 1):
                    bit = 1 << v
                    spot = -1
                    count = 0
                    for i in unit:
                        if dom[i] & bit:
                            count += 1
                            spot = i
                            if count > 1:
                                break
                    if count == 0:
                        return None
                    if count == 1 and dom[spot] != bit:
                        dom[spot] = bit
                        changed = True
        return dom

    def search(dom):
        dom = propagate(dom)
        if dom is None:
            return None
        # Most constrained cell first.
        best, best_bits = -1, n + 1
        for i, d in enumerate(dom):
            bits = d.bit_count()
            if 1 < bits < best_bits:
                best, best_bits = i, bits
                if bits == 2:
                    break
        if best < 0:
            return dom
        d = dom[best]
        while d:
            bit = d & -d
            d ^= bit
            child = dom[:]
            child[best] = bit
            got = search(child)
            if got is not None:
                return got
        return None

    solved = search(dom)
    return [d.bit_length() - 1 for d in solved]

def main():
    names = []
    if os.path.isdir("/input"):
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
    if names:
        data = open("/input/" + names[0], "rb").read()
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    pos = 0
    out_lines = []
    if nums:
        t = nums[pos]; pos += 1
        for _ in range(t):
            n, k = nums[pos], nums[pos + 1]; pos += 2
            grid = nums[pos:pos + n * n]; pos += n * n
            cons = []
            for _ in range(k):
                r1, c1, r2, c2 = nums[pos:pos + 4]; pos += 4
                cons.append((r1 * n + c1, r2 * n + c2))
            sol = solve(n, grid, cons)
            for r in range(n):
                out_lines.append(" ".join(map(str, sol[r * n:(r + 1) * n])))
    text = "\n".join(out_lines) + ("\n" if out_lines else "")
    if names:
        os.makedirs("/output", exist_ok=True)
        with open("/output/" + names[0][:-3] + ".out", "w") as f:
            f.write(text)
    else:
        sys.stdout.write(text)

main()
