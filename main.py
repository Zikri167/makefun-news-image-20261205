#!/usr/bin/env python3
"""Entry program: publish the pre-rendered front page as /output/entry.png.

Standard library only, no network. Copies entry.png sitting next to this
file into the output directory (MAKEFUN_OUTPUT_DIR, default /output) so
every run writes byte-identical output.
"""
import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, mode=0o755)
        # makedirs mode is masked by umask; pin 0755 on the folder we
        # just created. A pre-existing output folder is never chmodded.
        os.chmod(out_dir, 0o755)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    os.chmod(dst, 0o644)


if __name__ == "__main__":
    main()
