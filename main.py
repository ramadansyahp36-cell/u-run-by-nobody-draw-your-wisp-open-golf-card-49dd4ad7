"""Entry program: copy the Wisp Open golf card to the output path."""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.png"
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.png"), out)
    print(out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
