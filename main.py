#!/usr/bin/env python3
"""Deliver the finished front-page image to the make.fun grader.

The artwork lives in this repository as ``entry.png``, right beside this
script.  Running the program places an untouched copy of that image into
the output directory and then proves the copy is faithful by comparing
SHA-256 digests of the two files.  The destination directory comes from
the ``MAKEFUN_OUTPUT_DIR`` environment variable and defaults to
``/output`` when the variable is not set.

Only the Python standard library is used, so the script runs anywhere a
plain Python 3 interpreter is available.
"""

import hashlib
import os
import shutil
import sys

IMAGE_FILENAME = "entry.png"
ENV_VAR_NAME = "MAKEFUN_OUTPUT_DIR"
DEFAULT_OUTPUT_DIR = "/output"
CHUNK_SIZE = 256 * 1024


def file_digest(path):
    """Hex SHA-256 of the file at *path*, streamed in fixed-size chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as stream:
        while True:
            block = stream.read(CHUNK_SIZE)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def source_image():
    """Path of the image stored in the repository, next to this script."""
    folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(folder, IMAGE_FILENAME)


def destination_dir():
    """Output directory requested by the environment, or the default."""
    return os.environ.get(ENV_VAR_NAME) or DEFAULT_OUTPUT_DIR


def copy_image(source, folder):
    """Copy *source* into *folder*, creating the folder if needed."""
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, IMAGE_FILENAME)
    shutil.copyfile(source, target)
    return target


def main():
    original = source_image()
    if not os.path.isfile(original):
        print(
            f"cannot deliver: {IMAGE_FILENAME} is missing from the "
            f"repository folder ({os.path.dirname(original)})",
            file=sys.stderr,
        )
        return 2
    target = copy_image(original, destination_dir())

    wanted = file_digest(original)
    actual = file_digest(target)
    if actual != wanted:
        print(
            "verification failed: the delivered copy does not match the "
            f"repository image (copy sha256={actual}, original "
            f"sha256={wanted})",
            file=sys.stderr,
        )
        return 1

    print(f"entry.png delivered to {target} (sha256 {actual})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
