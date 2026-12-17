import os

# Grid: the maze bytes padded with one row of '#' above and below, as a flat
# list of ints. Newlines (10), '#' (35) and padding are all walls, so the
# neighbours of n are n-1, n+1, n-W, n+W with no bounds checks. Open unvisited
# cells are exactly 46 ('.'); side A marks with 1, side B with 2.
#
# Bidirectional BFS, one whole level at a time from the smaller frontier.
# When side X (now at depth dx) first touches a cell marked by side Y, that
# cell has Y-distance exactly dy (it was reached in Y's latest level, since
# its neighbour in X's frontier is not in Y's region), so the answer is da+db.


def solve(maze):
    # Row stride including the newline; a single-row maze has no newline.
    W = maze.find(b"\n") + 1
    if not W:
        W = len(maze) + 1
    seen = list(b"#" * W + maze + b"#" * W)
    s = maze.find(b"S") + W
    e = maze.find(b"E") + W
    seen[s] = 1
    seen[e] = 2
    fa = [s]
    fb = [e]
    da = db = 0
    while fa and fb:
        nxt = []
        push = nxt.append
        if len(fa) <= len(fb):
            da += 1
            for n in fa:
                x = n - 1
                v = seen[x]
                if v == 46:
                    seen[x] = 1; push(x)
                elif v == 2:
                    return da + db
                x = n + 1
                v = seen[x]
                if v == 46:
                    seen[x] = 1; push(x)
                elif v == 2:
                    return da + db
                x = n - W
                v = seen[x]
                if v == 46:
                    seen[x] = 1; push(x)
                elif v == 2:
                    return da + db
                x = n + W
                v = seen[x]
                if v == 46:
                    seen[x] = 1; push(x)
                elif v == 2:
                    return da + db
            fa = nxt
        else:
            db += 1
            for n in fb:
                x = n - 1
                v = seen[x]
                if v == 46:
                    seen[x] = 2; push(x)
                elif v == 1:
                    return da + db
                x = n + 1
                v = seen[x]
                if v == 46:
                    seen[x] = 2; push(x)
                elif v == 1:
                    return da + db
                x = n - W
                v = seen[x]
                if v == 46:
                    seen[x] = 2; push(x)
                elif v == 1:
                    return da + db
                x = n + W
                v = seen[x]
                if v == 46:
                    seen[x] = 2; push(x)
                elif v == 1:
                    return da + db
            fb = nxt
    return -1


def main():
    idir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    odir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(idir) if f.endswith(".in"))
    with open(os.path.join(idir, name), "rb") as f:
        data = f.read()
    if b"\r" in data:  # tolerate CRLF input
        data = data.replace(b"\r\n", b"\n")
    # Drop trailing newlines so a final "\n\n" cannot create an empty maze.
    data = data.rstrip(b"\n")
    out = [b"%d" % solve(m) for m in data.split(b"\n\n")]
    os.makedirs(odir, exist_ok=True)
    with open(os.path.join(odir, name[:-3] + ".out"), "wb") as f:
        f.write(b"\n".join(out) + b"\n")


main()
