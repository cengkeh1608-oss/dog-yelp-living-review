"""Your Dog's One-Line Yelp Review of Living With You.

Writes the dog's review of its owner to /output/entry.txt.
The dog keeps count: 214 departures, 214 returns, one door frame.
"""

import os

LINE = (
    "Five stars. He has left me 214 times and come back 214 times. "
    "The one time he was late, I ate the door frame. We do not discuss it."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
