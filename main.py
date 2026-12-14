import os

_BITS = tuple(1 << k for k in range(128))  # vertex bits; spec caps N at 40

def solve(n, adj):
    # Exact minimum vertex cover = n - maximum independent set (MIS).
    # Per connected component: min-degree greedy incumbent, then branch
    # and bound over vertex bitmasks with degree<=1 reductions and a
    # greedy clique-cover upper bound on the MIS size still reachable.
    dense = sum(a.bit_count() for a in adj) >= 42 * n  # avg degree >= 21
    # Branch vertex is least-degree when dense, most-degree otherwise.
    # XOR-ing degrees with flip (all-ones above any possible degree)
    # reverses their order, so one extremum scan serves both cases
    # instead of tracking min and max on every search node.
    flip = (1 << n.bit_length()) - 1 if dense else 0

    def component(mask, adj=adj, bc=int.bit_count):
        m = mask
        best = 0
        while m:  # greedy independent set, least neighbours first
            mm = m
            bd = 99
            bb = bnb = 0
            while mm:
                b = mm & -mm
                mm ^= b
                nb = adj[b.bit_length() - 1] & m
                d = bc(nb)
                if d < bd:
                    bd = d
                    bb = b
                    bnb = nb
                    if d == 0:  # cannot beat it; same pick as a full scan
                        break
            best += 1
            m &= ~(bb | bnb)

        def f(mask, cur, adj=adj, flip=flip, bc=int.bit_count):
            nonlocal best
            while True:
                mm = mask
                found = False
                bd = -1
                bb = bnb = 0
                while mm:
                    b = mm & -mm
                    mm ^= b
                    nb = adj[b.bit_length() - 1] & mask
                    if nb & (nb - 1) == 0:  # degree 0 or 1: always take it
                        cur += 1
                        mask &= ~(b | nb)
                        found = True
                        break
                    d = bc(nb) ^ flip
                    if d > bd:
                        bd = d
                        bb = b
                        bnb = nb
                if not found or not mask:
                    break
            if not mask:
                if cur > best:
                    best = cur
                return
            limit = best - cur
            if mask.bit_count() <= limit:
                return
            cnt = 0  # greedy clique cover; stop once it cannot prune
            m = mask
            while m:
                cnt += 1
                if cnt > limit:
                    break
                b = m & -m
                m ^= b
                cand = adj[b.bit_length() - 1] & m
                while cand:
                    b2 = cand & -cand
                    m ^= b2
                    cand &= adj[b2.bit_length() - 1]
            if cnt <= limit:
                return
            if flip:  # dense: bb is least-degree, take it first
                f(mask & ~(bb | bnb), cur + 1)
                f(mask & ~bb, cur)
            else:  # bb is most-degree, drop it first
                f(mask & ~bb, cur)
                f(mask & ~(bb | bnb), cur + 1)

        f(mask, 0)
        return best

    total = 0
    rest = (1 << n) - 1
    while rest:
        seed = rest & -rest
        comp = seed
        frontier = adj[seed.bit_length() - 1] & rest
        while frontier:
            comp |= frontier
            new = 0
            mm = frontier
            while mm:
                b = mm & -mm
                mm ^= b
                new |= adj[b.bit_length() - 1]
            frontier = new & rest & ~comp
        total += component(comp)
        rest &= ~comp
    return n - total

def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(indir)[0]
    with open(indir + "/" + name, "rb") as fh:
        data = list(map(int, fh.read().split()))
    out = []
    bits = _BITS
    i = 1
    for _ in range(data[0]):
        n = data[i]
        m = data[i + 1]
        i += 2
        adj = [0] * n
        for _ in range(m):
            u = data[i]
            v = data[i + 1]
            i += 2
            adj[u] |= bits[v]
            adj[v] |= bits[u]
        out.append(str(solve(n, adj)))
    fd = os.open(outdir + "/" + name[:-3] + ".out",
                 os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    os.write(fd, ("\n".join(out) + "\n").encode())
    os._exit(0)  # skip interpreter shutdown the null control never pays

if __name__ == "__main__":
    main()
