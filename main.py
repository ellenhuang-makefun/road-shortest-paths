import os
from _heapq import heappop, heappush, heapify
from _json import make_scanner


class _Ctx:
    object_hook = None
    object_pairs_hook = None
    parse_int = int
    parse_float = float
    parse_constant = int
    strict = True
    memo = {}


_TABLE = bytes.maketrans(b" \n", b",,")
_INF = 1 << 62


def _read_ints():
    folder = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    name = os.listdir(folder)[0]
    with open(os.path.join(folder, name), "rb") as handle:
        data = handle.read()
    text = "[" + data[:-1].translate(_TABLE).decode() + "]"
    return make_scanner(_Ctx())(text, 0)[0], name



def _solve_one(a, i):
    n = a[i]
    m = a[i + 1]
    s = a[i + 2]
    i += 3
    hubs = a[i:i + s]
    i += s
    adj = [[] for _ in range(n)]
    j = i + 3 * m
    for u, v, w in zip(a[i:j:3], a[i + 1:j:3], a[i + 2:j:3]):
        adj[u].append(w << 13 | v)
    return n, hubs, adj, j



def _dijkstra(n, hubs, adj):
    dist = [_INF] * n
    heap = hubs[:]
    for h in heap:
        dist[h] = h
    heapify(heap)
    pop = heappop
    push = heappush
    count = 0
    total = 0
    while heap:
        x = pop(heap)
        u = x & 8191
        if x != dist[u]:
            continue
        count += 1
        total += x >> 13
        if count == n:
            break
        base = x - u
        for e in adj[u]:
            nd = base + e
            v = e & 8191
            if nd < dist[v]:
                dist[v] = nd
                push(heap, nd)
    return count, total



def main():
    a, name = _read_ints()
    answers = []
    i = 1
    for _ in range(a[0]):
        n, hubs, adj, i = _solve_one(a, i)
        count, total = _dijkstra(n, hubs, adj)
        answers.append(str(count) + " " + str(total))
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    out_name = name.rsplit(".", 1)[0] + ".out"
    with open(os.path.join(folder, out_name), "w") as handle:
        handle.write("\n".join(answers) + "\n")


if __name__ == "__main__":
    main()
