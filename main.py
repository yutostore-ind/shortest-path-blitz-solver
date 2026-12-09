"""Shortest-path solver for the Make.fun "Shortest Path Blitz" bounty.

Reads one test case from /input/<id>.in and writes the answers to
/output/<id>.out. For each query (s, t) the answer is the least total
weight of a directed path from s to t, or -1 when t is unreachable.

Method: Dijkstra (heapq) once per distinct query source, stopping as
soon as every target asked from that source is settled, with repeated
(s, t) pairs answered from one run. All arithmetic is exact Python
integers (path totals can pass 2**53), weights are non-negative so
Dijkstra applies, and zero weights / zero cycles are handled.
"""

import os
from heapq import heappush, heappop


def main():
    in_dir = "/input"
    in_name = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_name = name
            break
    if in_name is None:
        in_name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, in_name), "rb") as fh:
        data = fh.read()

    nums = map(int, data.split())
    n = next(nums)
    m = next(nums)
    q = next(nums)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(nums)
        v = next(nums)
        w = next(nums)
        adj[u].append((v, w))

    # Group queries by source, then by target (repeated pairs share one
    # list of answer slots, so each distinct (s, t) is answered once).
    by_source = {}
    for qi in range(q):
        s = next(nums)
        t = next(nums)
        targets = by_source.get(s)
        if targets is None:
            by_source[s] = {t: [qi]}
        else:
            slots = targets.get(t)
            if slots is None:
                targets[t] = [qi]
            else:
                slots.append(qi)

    ans = [-1] * q
    dist = [0] * n
    seen = [0] * n
    mark = 0

    for s, targets in by_source.items():
        mark += 1
        remaining = len(targets)
        dist[s] = 0
        seen[s] = mark
        heap = [(0, s)]
        get_slots = targets.get
        pop = heappop
        push = heappush
        while heap:
            d, u = pop(heap)
            if seen[u] != mark or d != dist[u]:
                continue
            slots = get_slots(u)
            if slots is not None:
                for qi in slots:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    push(heap, (nd, v))

    out_id = in_name[:-3] if in_name.endswith(".in") else in_name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", out_id + ".out"), "w") as fh:
        fh.write("\n".join(map(str, ans)))
        fh.write("\n")


if __name__ == "__main__":
    main()
