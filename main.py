"""Copy the front-page image to the output directory.

This entry is deliberately minimal: the artwork lives in the
repository as ``entry.png`` and this program only places a copy of it
where the grader expects it.  It uses the standard library alone,
touches no network, and produces the same bytes on every run.
"""

import os
import shutil

IMAGE_NAME = "entry.png"


def source_image_path():
    """Return the path of the image shipped next to this script."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(script_dir, IMAGE_NAME)


def output_dir():
    """Pick the destination folder for the copied image."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "out")


def run():
    """Copy the image and report where it landed."""
    source = source_image_path()
    dest_dir = output_dir()
    os.makedirs(dest_dir, exist_ok=True)
    destination = os.path.join(dest_dir, IMAGE_NAME)
    shutil.copyfile(source, destination)
    # Only the copied file is made world-readable.  The destination
    # folder itself is never touched: it may belong to someone else,
    # and changing its permissions is not ours to do.
    os.chmod(destination, 0o644)
    size = os.path.getsize(destination)
    print(f"Wrote {destination} ({size} bytes)")


if __name__ == "__main__":
    run()
