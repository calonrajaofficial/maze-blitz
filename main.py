"""64-Maze Blitz: fastest exact shortest-path solver (Python 3.13, stdlib only).

Reads one batch from /input/<id>.in, writes one answer per maze to
/output/<id>.out. Standard input/output are NOT used (stdin is closed and
stdout is unread when graded).

Method: bidirectional breadth-first search, one layer at a time, alternating
strictly between the start side and the exit side, over a flat grid padded
with walls. The grid is a bytearray: '#' (35) is wall/padding, cells visited
from 'S' are marked 37, cells visited from 'E' are marked 36, open cells
('.', 'S', 'E' = 46/69/83) are all > 37, so one comparison tells open from
wall-or-visited. The first meeting of the two frontiers gives the shortest
distance ds + de (the two depths grow by exactly one per half-layer, so the
first meeting is at ds + de == shortest distance). Either frontier running
dry means the exit is unreachable (-1) — no need to exhaust the other side.
"""

import os


def bfs(rows, r, c):
    """Shortest 4-directional steps from 'S' to 'E' in one maze, or -1."""
    w = c + 2
    grid = bytearray(b"#" * ((r + 2) * w))
    for i, row in enumerate(rows):
        o = (i + 1) * w + 1
        grid[o:o + c] = row
    flat = b"".join(rows)
    s = flat.find(b"S")
    e = flat.find(b"E")
    sp = (s // c + 1) * w + (s % c) + 1
    ep = (e // c + 1) * w + (e % c) + 1
    grid[sp] = 37
    grid[ep] = 36
    cur_s = [sp]
    cur_e = [ep]
    ds = 0
    de = 0
    while cur_s and cur_e:
        # one layer from S
        ds += 1
        nxt = []
        ap = nxt.append
        for i in cur_s:
            j = i - 1
            v = grid[j]
            if v == 36:
                return ds + de
            if v > 37:
                grid[j] = 37
                ap(j)
            j = i + 1
            v = grid[j]
            if v == 36:
                return ds + de
            if v > 37:
                grid[j] = 37
                ap(j)
            j = i - w
            v = grid[j]
            if v == 36:
                return ds + de
            if v > 37:
                grid[j] = 37
                ap(j)
            j = i + w
            v = grid[j]
            if v == 36:
                return ds + de
            if v > 37:
                grid[j] = 37
                ap(j)
        cur_s = nxt
        if not cur_s:
            break
        # one layer from E
        de += 1
        nxt = []
        ap = nxt.append
        for i in cur_e:
            j = i - 1
            v = grid[j]
            if v == 37:
                return ds + de
            if v > 37:
                grid[j] = 36
                ap(j)
            j = i + 1
            v = grid[j]
            if v == 37:
                return ds + de
            if v > 37:
                grid[j] = 36
                ap(j)
            j = i - w
            v = grid[j]
            if v == 37:
                return ds + de
            if v > 37:
                grid[j] = 36
                ap(j)
            j = i + w
            v = grid[j]
            if v == 37:
                return ds + de
            if v > 37:
                grid[j] = 36
                ap(j)
        cur_e = nxt
    return -1


def solve(data):
    """data: raw bytes of one test file. Returns the answer text."""
    tok = data.split()
    t = int(tok[0])
    p = 1
    out = []
    ap = out.append
    bf = bfs
    for _ in range(t):
        r = int(tok[p])
        c = int(tok[p + 1])
        p += 2
        rows = tok[p:p + r]
        p += r
        ap(str(bf(rows, r, c)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAZE_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAZE_OUTPUT_DIR", "/output")
    name = sorted(os.listdir(in_dir))[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    stem, _ = os.path.splitext(name)          # "ex1-brief" dari "ex1-brief.in"
    with open(os.path.join(out_dir, stem + ".out"), "wb") as f:
        f.write(ans.encode())


if __name__ == "__main__":
    main()
