"""Write the one-sentence Wi-Fi backup plan to entry.txt."""

import os
import sys

PLAN = (
    "When the Wi-Fi dies, I'll invite both neighbours over for "
    "emergency tomato soup and sit beside whoever still has five bars."
)


def main(argv):
    out_dir = argv[1] if len(argv) > 1 else "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry:
        entry.write(PLAN)
    os.chmod(entry_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
