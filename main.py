# Shortest Path Blitz: exact solver, Python 3.13 standard library only.
#
# Contract (per the competition's RULES.txt, which overrides the brief):
# - The program is main.py at the repo root. It reads one case from
#   /input/<id>.in (the only file in /input) and writes answers to
#   /output/<id>.out. Standard input is closed; standard output is not read.
#   The grader stands each mount in for itself in the environment
#   (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR).
# - Input: first line "N M Q", then M lines "u v w" (directed edge u->v,
#   weight w), then Q lines "s t" (query). 1 <= N <= 25000, 0 <= M <= 60000,
#   1 <= Q <= 50000, 0 <= w <= 10^12. Self-loops, parallel edges and zero
#   weights occur. Answer per query: exact least total weight (can pass
#   2^53, so integers throughout, never floats) or -1 when unreachable.
# - Local test override (not used by the grader): main.py [infile [outfile]].
#
# Method: queries grouped by source; one Dijkstra per distinct source,
# stopped once that source's targets are all settled. The distance array
# is allocated once and only touched entries are reset between sources,
# so many-source cases pay for their reach, not for N per source. Heap
# entries pack (distance, node) into one integer (node < 2^15). When
# every edge weight is at most 64 the search is Dial's bucket Dijkstra
# (circular buckets, exact for integer weights); otherwise a binary heap.
import os
import sys
from heapq import heappop, heappush

INF = float("inf")
DIAL_MAX_W = 64


def solve(data):
    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    maxw = 0
    base = 3
    for u, v, w in zip(nums[base:base + 3 * m:3],
                       nums[base + 1:base + 3 * m:3],
                       nums[base + 2:base + 3 * m:3]):
        adj[u].append((v, w))
        if w > maxw:
            maxw = w
    # Group queries by source: source -> flat [target, index, target, ...].
    groups = {}
    i = base + 3 * m
    for idx in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        g = groups.get(s)
        if g is None:
            groups[s] = [t, idx]
        else:
            g.append(t)
            g.append(idx)
    ans = [0] * q
    dist = [INF] * n
    mark = [0] * n
    search = _dial if maxw <= DIAL_MAX_W else _heap
    run_id = 0
    for s, g in groups.items():
        run_id += 1
        targets = set(g[::2])
        for t in targets:
            mark[t] = run_id
        touched = search(adj, s, len(targets), dist, mark, run_id, maxw)
        for j in range(0, len(g), 2):
            d = dist[g[j]]
            ans[g[j + 1]] = -1 if d == INF else d
        for u in touched:
            dist[u] = INF
    return ("\n".join(map(str, ans)) + "\n").encode()


def _heap(adj, s, remaining, dist, mark, run_id, maxw):
    """Dijkstra from s; stops when every marked target is settled.

    Returns the list of nodes whose dist entry was set (for reset).
    Heap keys pack (distance, node) as (distance << 15) | node.
    """
    dist[s] = 0
    touched = [s]
    heap = [s]
    push = heappush
    pop = heappop
    while heap:
        key = pop(heap)
        u = key & 32767
        d = key >> 15
        if d != dist[u]:
            continue
        if mark[u] == run_id:
            remaining -= 1
            if remaining == 0:
                break
        for v, w in adj[u]:
            nd = d + w
            dv = dist[v]
            if nd < dv:
                if dv == INF:
                    touched.append(v)
                dist[v] = nd
                push(heap, (nd << 15) | v)
    return touched


def _dial(adj, s, remaining, dist, mark, run_id, maxw):
    """Dial's bucket Dijkstra for small integer weights (maxw <= 64).

    Queued distances always lie within [cur, cur + maxw], so a circular
    array of maxw + 1 buckets holds them exactly.
    """
    size = maxw + 1
    buckets = [[] for _ in range(size)]
    dist[s] = 0
    touched = [s]
    buckets[0].append(s)
    queued = 1
    cur = 0
    idx = 0
    while queued:
        bucket = buckets[idx]
        while bucket:
            u = bucket.pop()
            queued -= 1
            if dist[u] != cur:
                continue
            if mark[u] == run_id:
                remaining -= 1
                if remaining == 0:
                    return touched
            for v, w in adj[u]:
                nd = cur + w
                dv = dist[v]
                if nd < dv:
                    if dv == INF:
                        touched.append(v)
                    dist[v] = nd
                    buckets[(idx + w) % size].append(v)
                    queued += 1
        cur += 1
        idx += 1
        if idx == size:
            idx = 0
    return touched


def main(argv):
    if len(argv) > 1:
        infile = argv[1]
        outfile = argv[2] if len(argv) > 2 else None
    else:
        input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
        names = [f for f in os.listdir(input_dir) if f.endswith(".in")]
        infile = os.path.join(input_dir, names[0])
        outfile = os.path.join(output_dir, names[0][:-3] + ".out")
    with open(infile, "rb") as f:
        data = f.read()
    out = solve(data)
    if outfile is None:
        sys.stdout.buffer.write(out)
    else:
        with open(outfile, "wb") as f:
            f.write(out)


if __name__ == "__main__":
    main(sys.argv)
