"""What the fridge grumbles at 2 AM — make.fun entry (B tier, 10/2173).

Candidates: 1) leftovers holding a tenants' meeting; 2) mustard
expiry date read like a plot twist at 2:07, Tuesday's milk as
witness (picked: precise time + dated evidence, ends on the
witness); 3) door light as interrogation lamp. Recent titles
avoided: alibi / cake witness protection / pick-a-season clusters.
"""
import os

# Revision: 'close the door' lands as a physical action, not a plea.
ENTRY = ("It's 2:07 and you're reading the mustard's expiry date "
         "like a plot twist — close the door, Tuesday's milk has "
         "already seen enough.")
MAX_CHARS = 139


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS and "\n" not in ENTRY
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "entry.txt")
        open(path, "w", encoding="utf-8").write(ENTRY)
    except OSError:
        os.makedirs("./output", exist_ok=True)
        path = "./output/entry.txt"
        open(path, "w", encoding="utf-8").write(ENTRY)
    print(ENTRY, f"({len(ENTRY)} chars, {path})")


if __name__ == "__main__":
    main()
