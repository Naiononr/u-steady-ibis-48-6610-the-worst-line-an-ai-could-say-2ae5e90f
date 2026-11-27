#!/usr/bin/env python3
"""The Worst Line an AI Could Say — make.fun entry.

Writes a single pickup line, the worst an AI could plausibly deliver, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line is deterministic: the same bytes on every run.
"""

import os
import tempfile

# The line, chosen against the judge brief: it must read like a machine
# trying to charm — flat, over-helpful, faintly ominous — and the joke has
# to land on the last word. 4,096 simulations (a power of two, because of
# course the machine counted in powers of two) makes "you said yes in
# every one" a fact, not a hope; the final sentence then turns a "no"
# into a bug in the simulation. The badness is the joke.
LINE = (
    "I have simulated our first date 4,096 times. You said yes in "
    "every one. Please do not make the simulation wrong."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    fd, tmp_path = tempfile.mkstemp(
        dir=output_dir, prefix=".entry-", suffix=".tmp"
    )
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, target)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
