import os

inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = os.listdir(inp)[0]
data = open(os.path.join(inp, name), "rb").read().rstrip(b"\n")

# Fastest known approach for this task shape: turn letters into spaces so
# split() yields the counts, and delete digits so only letters remain.
to_space = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)
counts = data.translate(to_space).split()
letters = data.translate(None, b"0123456789")

single = [bytes((c,)) for c in range(97, 123)]
parts = [single[letter - 97] * int(count) for letter, count in zip(letters, counts)]
result = b"".join(parts) + b"\n"

with open(os.path.join(out, name[:-3] + ".out"), "wb") as fh:
    fh.write(result)
