"""First-to-Pass Even-Square Sum.

Read the single .in file from MAKEFUN_INPUT_DIR (fallback /input), sum the
squares of its even integers exactly, and write the decimal answer plus a
newline to the same-stem .out file in MAKEFUN_OUTPUT_DIR (fallback /output).
"""

import os


def solve(data):
    total = 0
    # Cache of squared values keyed by the sign-stripped token, so repeat-
    # heavy lines parse and square each distinct even value only once.
    # Only short tokens are cached: a huge distinct value is cheaper to
    # recompute than to keep as a dict key, and this bounds cache memory.
    cache = {}
    cache_get = cache.get
    # Parity comes from the last digit byte (ASCII '0','2','4','6','8'),
    # so odd tokens (even 1000-digit ones) are never converted. Even
    # tokens use exact Python big ints; no float, no fixed width.
    for token in data.split():
        if token[-1] in (48, 50, 52, 54, 56):
            key = token[1:] if token[:1] == b"-" else token
            if key == b"0":
                continue
            if len(key) <= 40:
                square = cache_get(key)
                if square is None:
                    value = int(key)
                    square = value * value
                    cache[key] = square
                total += square
            else:
                value = int(key)
                total += value * value
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(name for name in os.listdir(input_dir) if name.endswith(".in"))
    if not names:
        names = sorted(os.listdir(input_dir))
    name = names[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, stem + ".out"), "wb") as handle:
        handle.write(str(solve(data)).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
