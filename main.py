"""Last Words at One Percent: a phone battery's farewell at 1%."""

import os

ENTRY = "One percent left, so here it is: I carried your 4 a.m. scrolls, your 200 open tabs, and your 'just one more episode' \u2014 tell them I died doing what I loved: judging you silently."

assert ENTRY.strip() and len(ENTRY) <= 200 and "\n" not in ENTRY

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
