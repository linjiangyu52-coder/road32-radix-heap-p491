import os
import sys
from _heapq import heappop, heappush


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    pos = 1
    lines = []
    append_line = lines.append
    for _ in range(nums[0]):
        n = nums[pos]
        m = nums[pos + 1]
        s = nums[pos + 2]
        pos += 3
        hubs = nums[pos:pos + s]
        pos += s
        adj = [[] for _ in range(n)]
        end = pos + 3 * m
        while pos < end:
            u = nums[pos]
            v = nums[pos + 1]
            if u != v:
                # Pack a road into one int: target in the high bits,
                # length (below 2**20) in the low bits.
                adj[u].append((v << 20) | nums[pos + 2])
            pos += 3
        dist = [-1] * n
        heap = []
        for h in hubs:
            if dist[h] < 0:
                dist[h] = 0
                heap.append(h)
        # Heap entries pack distance and node: (distance << 13) | node,
        # since node ids stay below 8192. Plain int compares in C.
        reached = 0
        total = 0
        while heap:
            entry = heappop(heap)
            u = entry & 8191
            d = entry >> 13
            if d != dist[u]:
                continue
            reached += 1
            total += d
            if reached == n:
                break
            for road in adj[u]:
                v = road >> 20
                nd = d + (road & 1048575)
                dv = dist[v]
                if dv < 0 or nd < dv:
                    dist[v] = nd
                    heappush(heap, (nd << 13) | v)
        append_line(f"{reached} {total}")
    return "\n".join(lines) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [name for name in os.listdir(in_dir) if name.endswith(".in")]
    except OSError:
        names = []
    if not names:
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    os.makedirs(out_dir, exist_ok=True)
    for name in names:
        with open(os.path.join(in_dir, name), "rb") as fh:
            answer = solve(fh.read())
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(answer)


if __name__ == "__main__":
    main()
