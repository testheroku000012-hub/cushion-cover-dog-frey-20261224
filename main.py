#!/usr/bin/env python3
"""The Cushion Cover Alibi: a golden retriever inside the empty cover.

The dog sits proudly inside the zippered cover of the cushion it
exploded, fluff on its nose, pretending nothing happened.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = os.path.join(HERE, "cushion-cover-dog.jpg")


def main() -> None:
    assert os.path.getsize(IMAGE) <= 1_048_576
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(IMAGE, "/output/entry.png")


if __name__ == "__main__":
    main()
