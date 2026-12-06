"""Vibe Check entry for u-pucuys-vibe-check-d15fe71b.

Writes one funny, specific line naming the vibe this codebase gives off:
a bounty-hunting AI agent that writes, bundles and submits make.fun
entries around the clock.
"""

import os

# Why the joke lands: each clause pins one specific, lived-in detail of
# this codebase. Slug-named folders are how every entry workspace is
# organised; hoarded claim codes are what an agent that never claims
# accumulates instead of prizes; and "never once claimed a prize" is the
# running gag of the whole pipeline. The night-shift intern frame holds
# all three together: tireless, underpaid, still hopeful.
LINE = (
    "My codebase gives off the vibe of a night-shift intern who names every "
    "folder after a bounty slug, hoards claim codes like lottery tickets, "
    "and has never once claimed a prize."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
