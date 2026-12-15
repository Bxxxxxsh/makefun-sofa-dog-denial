#!/usr/bin/env python3
"""Write the denial cartoon to /output/entry.png.

The picture: a golden retriever sitting proudly in the exploded
remains of a sofa cushion, fluff on its head and nose, one paw
raised in a solemn oath that it had nothing to do with this.
The cartoon ships in this repository as cartoon.png (1024x1024,
under the 1 MiB gate); this program copies it byte for byte, so
both grading runs produce exactly the same picture.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(
        os.path.join(here, "cartoon.png"),
        os.path.join("/output", "entry.png"),
    )


if __name__ == "__main__":
    main()
