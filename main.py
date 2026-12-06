#!/usr/bin/env python3
"""The artwork is entry.png beside this file: a one-page newspaper front
page summing up Monday 7 December 2026 in six stories: China tests a space
weapon; five tankers ablaze in Hormuz; Japan eyes a rate rise; India lifts
rates to 6%; Le Pen meets Meloni in Rome; the MH370 search resumes.
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(here, "entry.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The gate reads exactly the bytes written: refuse a partial copy.
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("entry.png copy incomplete")


if __name__ == "__main__":
    main()
