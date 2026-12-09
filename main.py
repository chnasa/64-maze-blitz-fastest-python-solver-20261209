"""64-Maze Blitz: fastest exact shortest-path solver for batches of mazes.

Reads every batch file in /input (<id>.in) and writes one answer per maze
to the matching /output/<id>.out (grading mode). If there is no .in file
in /input, reads from stdin and writes to stdout instead (sample-check
mode).

Method: bidirectional breadth-first search over a flat grid padded with
walls. The grid is stored as one byte per cell; walls are pre-marked in
two distance lists built straight from the wall map (C-level list copy),
so the inner loop needs no separate wall test. The search expands the
smaller frontier first and stops as soon as the two sides meet. Exact:
it returns the fewest 4-directional steps from S to E, or -1.

Python 3.13, standard library only (os, sys), no network, deterministic.
"""

import os
import sys

_TABLE = bytearray(256)
_TABLE[35] = 1  # '#' -> 1 (wall), everything else -> 0 (open)
WALL_TABLE = bytes(_TABLE)
del _TABLE


def solve(data):
    toks = data.split()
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
        wall = b'#' * W
        # Padded grid: wall rows top/bottom, '#' at both ends of each row.
        raw = wall + b'#' + b'##'.join(rows) + b'#' + wall
        s = raw.find(b'S')
        e = raw.find(b'E')
        vis = bytearray(raw.translate(WALL_TABLE))
        # Distance lists (depth + 1; 0 = unvisited). Walls start at 1, so a
        # cell with value 0 is open and unvisited by that side.
        ds = list(vis)
        de = list(vis)
        ds[s] = 1
        de[e] = 1
        cur_s = [s]
        cur_e = [e]
        d_s = 1
        d_e = 1
        ans = -1
        while cur_s and cur_e:
            if len(cur_s) <= len(cur_e):
                nxt = []
                ap = nxt.append
                nd = d_s + 1
                for x in cur_s:
                    n = x - 1
                    if ds[n] == 0:
                        if de[n]:
                            ans = nd + de[n] - 2
                            cur_s = cur_e = None
                            break
                        ds[n] = nd
                        ap(n)
                    n = x + 1
                    if ds[n] == 0:
                        if de[n]:
                            ans = nd + de[n] - 2
                            cur_s = cur_e = None
                            break
                        ds[n] = nd
                        ap(n)
                    n = x - W
                    if ds[n] == 0:
                        if de[n]:
                            ans = nd + de[n] - 2
                            cur_s = cur_e = None
                            break
                        ds[n] = nd
                        ap(n)
                    n = x + W
                    if ds[n] == 0:
                        if de[n]:
                            ans = nd + de[n] - 2
                            cur_s = cur_e = None
                            break
                        ds[n] = nd
                        ap(n)
                if cur_s is None:
                    break
                cur_s = nxt
                d_s = nd
            else:
                nxt = []
                ap = nxt.append
                nd = d_e + 1
                for x in cur_e:
                    n = x - 1
                    if de[n] == 0:
                        if ds[n]:
                            ans = nd + ds[n] - 2
                            cur_s = cur_e = None
                            break
                        de[n] = nd
                        ap(n)
                    n = x + 1
                    if de[n] == 0:
                        if ds[n]:
                            ans = nd + ds[n] - 2
                            cur_s = cur_e = None
                            break
                        de[n] = nd
                        ap(n)
                    n = x - W
                    if de[n] == 0:
                        if ds[n]:
                            ans = nd + ds[n] - 2
                            cur_s = cur_e = None
                            break
                        de[n] = nd
                        ap(n)
                    n = x + W
                    if de[n] == 0:
                        if ds[n]:
                            ans = nd + ds[n] - 2
                            cur_s = cur_e = None
                            break
                        de[n] = nd
                        ap(n)
                if cur_s is None:
                    break
                cur_e = nxt
                d_e = nd
        out.append(ans)
    return ('\n'.join(str(a) for a in out) + '\n').encode()


def main():
    try:
        names = os.listdir('/input')
    except OSError:
        names = []
    in_files = sorted(n for n in names if n.endswith('.in'))
    if in_files:
        os.makedirs('/output', exist_ok=True)
        for name in in_files:
            with open('/input/' + name, 'rb') as fh:
                data = fh.read()
            with open('/output/' + name[:-3] + '.out', 'wb') as fh:
                fh.write(solve(data))
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))


main()
