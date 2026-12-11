import os

WALL = 35


def solve_maze(g, W, s_idx, e_idx):
    g[s_idx] = WALL
    frontier = [s_idx]
    d = 0
    while frontier:
        d += 1
        nxt = []
        ap = nxt.append
        for i in frontier:
            j = i - 1
            if g[j] != WALL:
                if j == e_idx:
                    return d
                g[j] = WALL
                ap(j)
            j = i + 1
            if g[j] != WALL:
                if j == e_idx:
                    return d
                g[j] = WALL
                ap(j)
            j = i - W
            if g[j] != WALL:
                if j == e_idx:
                    return d
                g[j] = WALL
                ap(j)
            j = i + W
            if g[j] != WALL:
                if j == e_idx:
                    return d
                g[j] = WALL
                ap(j)
        frontier = nxt
    return -1


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    names.sort()
    name = names[0]
    toks = open("/input/" + name, "rb").read().split()
    t = int(toks[0])
    k = 1
    out = []
    for _ in range(t):
        R = int(toks[k])
        C = int(toks[k + 1])
        k += 2
        rows = toks[k:k + R]
        k += R
        W = C + 2
        s_idx = -1
        e_idx = -1
        g = bytearray(b"#" * ((R + 2) * W))
        for r in range(R):
            row = rows[r]
            o = (r + 1) * W + 1
            g[o:o + C] = row
            si = row.find(b"S")
            if si >= 0:
                s_idx = o + si
            ei = row.find(b"E")
            if ei >= 0:
                e_idx = o + ei
        out.append(str(solve_maze(g, W, s_idx, e_idx)))
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(out))
        f.write("\n")


main()
