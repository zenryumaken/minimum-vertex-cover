import os
def alpha_bbmc(adj, alive, best):
    cadj = [0] * len(adj)
    m = alive
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        cadj[v] = alive & ~adj[v] & ~lsb
        m &= ~lsb
    best = [best]
    def expand(P, depth):
        verts = []
        colors = []
        va = verts.append
        ca = colors.append
        k = 0
        p = P
        while p:
            k += 1
            q = p
            while q:
                lsb = q & -q
                v = lsb.bit_length() - 1
                va(v)
                ca(k)
                p &= ~lsb
                q &= ~lsb
                q &= ~cadj[v]
        b = best[0]
        for idx in range(len(verts) - 1, -1, -1):
            if depth + colors[idx] <= b:
                return
            v = verts[idx]
            newP = P & cadj[v]
            if newP:
                expand(newP, depth + 1)
                b = best[0]
            elif depth + 1 > b:
                best[0] = b = depth + 1
            P &= ~(1 << v)
    expand(alive, 0)
    return best[0]
def alpha_br(adj, alive, best):
    cadj = [0] * len(adj)
    m = alive
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        cadj[v] = alive & ~adj[v] & ~lsb
        m &= ~lsb
    best = [best]
    def bound(P):
        k = 0
        p = P
        while p:
            k += 1
            q = p
            while q:
                lsb = q & -q
                v = lsb.bit_length() - 1
                p &= ~lsb
                q &= ~lsb
                q &= ~cadj[v]
        return k
    def solve(P, cur):
        while True:
            if not P:
                if cur > best[0]:
                    best[0] = cur
                return
            m = P
            acted = False
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m &= ~lsb
                nb = adj[v] & P
                d = nb.bit_count()
                if d == 0:
                    cur += 1
                    P &= ~lsb
                    acted = True
                    break
                if d == 1:
                    cur += 1
                    P &= ~lsb & ~nb
                    acted = True
                    break
                if d == 2:
                    a = (nb & -nb).bit_length() - 1
                    b = (nb & (nb - 1)).bit_length() - 1
                    if adj[a] >> b & 1:
                        cur += 1
                        P &= ~lsb & ~nb
                        acted = True
                        break
            if not acted:
                break
        if cur + bound(P) <= best[0]:
            return
        m = P
        bv = -1
        bd = -1
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m &= ~lsb
            d = (adj[v] & P).bit_count()
            if d > bd:
                bd = d
                bv = v
        solve(P & ~adj[bv] & ~(1 << bv), cur + 1)
        solve(P & ~(1 << bv), cur)
    solve(alive, 0)
    return best[0]
def greedy_alpha(adj, alive):
    verts = []
    m = alive
    while m:
        lsb = m & -m
        verts.append(lsb.bit_length() - 1)
        m &= ~lsb
    verts.sort(key=lambda v: (adj[v] & alive).bit_count())
    cand = alive
    chosen = 0
    for v in verts:
        if cand >> v & 1:
            chosen |= 1 << v
            cand &= ~adj[v] & ~(1 << v)
    def fill(ch):
        blocked = ch
        mm = ch
        while mm:
            lsb = mm & -mm
            blocked |= adj[lsb.bit_length() - 1]
            mm &= ~lsb
        free = alive & ~blocked
        while free:
            lsb = free & -free
            ch |= lsb
            free &= ~adj[lsb.bit_length() - 1] & ~lsb
        return ch
    chosen = fill(chosen)
    size = chosen.bit_count()
    banned = 0
    while True:
        cand = alive & ~chosen & ~banned
        progress = False
        while cand:
            lsb = cand & -cand
            v = lsb.bit_length() - 1
            cand &= ~lsb
            inter = adj[v] & chosen
            if inter and not inter & (inter - 1):
                trial = fill((chosen & ~inter) | lsb)
                if trial.bit_count() > size:
                    chosen = trial
                    size = chosen.bit_count()
                    banned = 0
                    progress = True
                    break
                banned |= lsb
        if not progress:
            return size
def matching_size(adj, alive, color):
    match_to = {}
    def try_k(u, seen):
        nb = adj[u] & alive
        while nb:
            lsb = nb & -nb
            w = lsb.bit_length() - 1
            nb &= ~lsb
            if w in seen:
                continue
            seen.add(w)
            if w not in match_to or try_k(match_to[w], seen):
                match_to[w] = u
                return True
        return False
    total = 0
    m = alive
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        m &= ~lsb
        if color[v] == 0 and try_k(v, set()):
            total += 1
    return total
def component_cover(adj, comp, ncomp):
    alive = comp
    offset = 0
    while alive:
        acted = False
        m = alive
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m &= ~lsb
            nb = adj[v] & alive
            d = nb.bit_count()
            if d == 0:
                offset += 1
                alive &= ~lsb
                acted = True
                break
            if d == 1:
                offset += 1
                alive &= ~lsb & ~nb
                acted = True
                break
            if d == 2:
                a = (nb & -nb).bit_length() - 1
                b = (nb & (nb - 1)).bit_length() - 1
                if adj[a] >> b & 1:
                    offset += 1
                    alive &= ~lsb & ~nb
                else:
                    w = len(adj)
                    wn = (adj[a] | adj[b]) & alive & ~lsb & ~nb
                    adj.append(wn)
                    mm = wn
                    while mm:
                        l2 = mm & -mm
                        adj[l2.bit_length() - 1] |= 1 << w
                        mm &= ~l2
                    alive = (alive & ~lsb & ~nb) | (1 << w)
                    offset += 1
                acted = True
                break
        if not acted:
            break
    if not alive:
        return ncomp - offset
    color = {}
    bipartite = True
    m = alive
    while m and bipartite:
        lsb = m & -m
        start = lsb.bit_length() - 1
        m &= ~lsb
        if start in color:
            continue
        color[start] = 0
        stack = [start]
        while stack and bipartite:
            v = stack.pop()
            nb = adj[v] & alive
            while nb:
                l2 = nb & -nb
                w = l2.bit_length() - 1
                nb &= ~l2
                if w not in color:
                    color[w] = color[v] ^ 1
                    stack.append(w)
                elif color[w] == color[v]:
                    bipartite = False
                    break
    if bipartite:
        alpha = offset + alive.bit_count() - matching_size(adj, alive, color)
        return ncomp - alpha
    best = greedy_alpha(adj, alive)
    cnt = alive.bit_count()
    degsum = 0
    m = alive
    while m:
        lsb = m & -m
        degsum += (adj[lsb.bit_length() - 1] & alive).bit_count()
        m &= ~lsb
    if cnt >= 20 and degsum <= 3.6 * cnt:
        alpha = offset + alpha_br(adj, alive, best)
    else:
        alpha = offset + alpha_bbmc(adj, alive, best)
    return ncomp - alpha
def solve_graph(n, adj):
    adj = adj[:]
    unseen = (1 << n) - 1
    total = 0
    while unseen:
        lsb = unseen & -unseen
        comp = 0
        stack = lsb
        while stack:
            l2 = stack & -stack
            v = l2.bit_length() - 1
            stack &= ~l2
            if comp >> v & 1:
                continue
            comp |= l2
            stack |= adj[v] & unseen & ~comp
        unseen &= ~comp
        if comp & (comp - 1):
            total += component_cover(adj, comp, comp.bit_count())
    return total
def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    for name in os.listdir(inp):
        if not name.endswith('.in'):
            continue
        fd = os.open(os.path.join(inp, name), os.O_RDONLY)
        chunks = []
        while True:
            chunk = os.read(fd, 1 << 16)
            if not chunk:
                break
            chunks.append(chunk)
        os.close(fd)
        ints = list(map(int, b''.join(chunks).split()))
        answers = []
        i = 1
        for _ in range(ints[0]):
            n, m = ints[i], ints[i + 1]
            i += 2
            adj = [0] * n
            for _ in range(m):
                u = ints[i]
                v = ints[i + 1]
                i += 2
                adj[u] |= 1 << v
                adj[v] |= 1 << u
            answers.append(str(solve_graph(n, adj)))
        fd = os.open(os.path.join(out, name[:-3] + '.out'),
                     os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
        os.write(fd, ('\n'.join(answers) + '\n').encode())
        os.close(fd)
if __name__ == '__main__':
    main()
    os._exit(0)
