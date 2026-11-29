#!/usr/bin/env python3
"""Deliver the 28 November 2026 front page to the grader's output folder.

The picture itself is baked into this repository as entry.png (a
1024x1024 newspaper front page drawn at build time). This little
program does the one job the competition rules bless for such an
entry: it finds that image next to itself and copies its bytes to
the output directory. Nothing is downloaded, nothing is random,
nothing depends on the clock, so two runs always write the same
bytes. Only the standard library is used.
"""

import os
import shutil


def image_next_to_this_file():
    """Return the absolute path of entry.png sitting beside main.py."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def pick_output_folder():
    """Work out where the image should land.

    The grader sets MAKEFUN_OUTPUT_DIR. When it is set, honour it.
    Otherwise use /output if that folder already exists, and fall
    back to ./out for a plain local run.
    """
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return wanted
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "out")


def deliver(source, folder):
    """Copy the image bytes into `folder` and leave them world-readable.

    The grader collects the output as a different user, so the copy
    is chmodded 0644 and the folder 0755 after it is created.
    """
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.png")
    shutil.copyfile(source, target)
    os.chmod(folder, 0o755)
    os.chmod(target, 0o644)
    return target


def main():
    source = image_next_to_this_file()
    folder = pick_output_folder()
    target = deliver(source, folder)
    size = os.path.getsize(target)
    print(f"Wrote {target} ({size} bytes)")


if __name__ == "__main__":
    main()
