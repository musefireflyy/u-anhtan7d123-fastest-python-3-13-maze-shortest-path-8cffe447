import os


def solve(chunk):
    # chunk: one maze, rows joined by LF, no trailing LF.
    nl = chunk.find(b"\n")
    cols = nl if nl >= 0 else len(chunk)
    stride = cols + 1
    # Pad with a row of newlines above and below. The LF at each row end
    # (and in the padding) acts as a wall, so no bounds checks are needed
    # and moves never wrap: left/right step onto an LF, up/down from the
    # edge rows step into the padding.
    pad = b"\n" * stride
    grid = bytearray(pad)
    grid += chunk
    grid += pad
    start = stride + chunk.find(b"S")
    goal = stride + chunk.find(b"E")
    # Visited marks live in the grid itself: 1 = reached from S,
    # 2 = reached from E. Open cells are '.' (46); everything else
    # ('#', LF, own mark) is ignored.
    grid[start] = 1
    grid[goal] = 2
    front_a = [start]
    front_b = [goal]
    dist_a = 0
    dist_b = 0
    # Bidirectional BFS, one whole level at a time, always expanding
    # the smaller frontier. The two visited balls are disjoint until
    # first contact, so any path is at least dist_a + dist_b + 1 long
    # and the first contact edge realises exactly that length. The
    # four neighbour checks are unrolled: building a tuple of offsets
    # per cell measurably costs on the largest mazes.
    g = grid
    while front_a and front_b:
        if len(front_a) <= len(front_b):
            nxt = []
            append = nxt.append
            for idx in front_a:
                nb = idx - stride
                v = g[nb]
                if v == 46:
                    g[nb] = 1
                    append(nb)
                elif v == 2:
                    return dist_a + dist_b + 1
                nb = idx + stride
                v = g[nb]
                if v == 46:
                    g[nb] = 1
                    append(nb)
                elif v == 2:
                    return dist_a + dist_b + 1
                nb = idx - 1
                v = g[nb]
                if v == 46:
                    g[nb] = 1
                    append(nb)
                elif v == 2:
                    return dist_a + dist_b + 1
                nb = idx + 1
                v = g[nb]
                if v == 46:
                    g[nb] = 1
                    append(nb)
                elif v == 2:
                    return dist_a + dist_b + 1
            front_a = nxt
            dist_a += 1
        else:
            nxt = []
            append = nxt.append
            for idx in front_b:
                nb = idx - stride
                v = g[nb]
                if v == 46:
                    g[nb] = 2
                    append(nb)
                elif v == 1:
                    return dist_a + dist_b + 1
                nb = idx + stride
                v = g[nb]
                if v == 46:
                    g[nb] = 2
                    append(nb)
                elif v == 1:
                    return dist_a + dist_b + 1
                nb = idx - 1
                v = g[nb]
                if v == 46:
                    g[nb] = 2
                    append(nb)
                elif v == 1:
                    return dist_a + dist_b + 1
                nb = idx + 1
                v = g[nb]
                if v == 46:
                    g[nb] = 2
                    append(nb)
                elif v == 1:
                    return dist_a + dist_b + 1
            front_b = nxt
            dist_b += 1
    return -1


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    if not names:
        names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = []
    if data.strip():
        for chunk in data.split(b"\n\n"):
            if chunk.endswith(b"\n"):
                chunk = chunk[:-1]
            if chunk:
                answers.append(str(solve(chunk)))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers))
        if answers:
            fh.write("\n")


if __name__ == "__main__":
    main()
