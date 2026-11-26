"""Entry program for the make.fun "The 3AM Commit Message" bounty.

It writes a single funny commit message to entry.txt inside the
output directory make.fun hands it through MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "fix: the bug was me all along \u2014 47 commits, one existential crisis, and a 3am confession later, I finally admit it"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/tmp/out")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
