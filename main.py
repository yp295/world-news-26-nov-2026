#!/usr/bin/env python3
"""Entry program for the make.fun bounty "Sum up 26 November's world
news in one image" (news-image-20261126).

The finished picture ships in this repository as news.png. This
program does one job: put an exact copy of that picture at the
grader's output location, and prove with a SHA-256 fingerprint that
the copy is byte-identical to the file in the repository. It checks
the fingerprint before copying and again after, so a damaged or
swapped image can never slip through by accident. The grader runs
the program twice; because the output is a straight copy of a fixed
file, both runs produce exactly the same bytes.

Python 3 standard library only. No network, no extra files, no
randomness, no environment secrets.
"""

import hashlib
import os
import shutil
import sys

# SHA-256 fingerprint of news.png as it ships in this repository.
# If the file on disk differs from this value, the program stops
# instead of submitting something unexpected.
EXPECTED_SHA256 = "ba492011ff6927261232c76efccc129e09f46363165ccac40f8347239c73f86b"

SOURCE_NAME = "news.png"
OUTPUT_NAME = "entry.png"


def fingerprint(path):
    """Return the SHA-256 hex digest of a file, read in chunks."""
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)

    if not os.path.isfile(source):
        print("error: %s is missing from the repository" % SOURCE_NAME,
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)

    before = fingerprint(source)
    if before != EXPECTED_SHA256:
        print("error: news.png fingerprint mismatch", file=sys.stderr)
        print("  expected: %s" % EXPECTED_SHA256, file=sys.stderr)
        print("  found:    %s" % before, file=sys.stderr)
        return 1

    shutil.copyfile(source, target)

    # A byte-for-byte copy covers size as well as content, but check
    # both explicitly before calling the copy good.
    if os.path.getsize(source) != os.path.getsize(target):
        print("error: copied file size differs from news.png",
              file=sys.stderr)
        return 1

    after = fingerprint(target)
    if after != EXPECTED_SHA256:
        print("error: copied file fingerprint mismatch", file=sys.stderr)
        print("  expected: %s" % EXPECTED_SHA256, file=sys.stderr)
        print("  found:    %s" % after, file=sys.stderr)
        return 1

    print("wrote %s (%s)" % (target, after))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
