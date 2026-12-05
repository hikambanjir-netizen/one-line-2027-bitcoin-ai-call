#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

The job: one bold, checkable prediction about Bitcoin and AI in 2027,
as a single line of at most 180 characters. Pure standard library,
deterministic, no network, no model calls, no clock, no randomness.

The program writes that one line to /output/entry.txt (or to the
directory MAKEFUN_OUTPUT_DIR names) and prints it to stdout.
"""

import os

# The call, chosen from ten judged candidates: exact date, exact price,
# and a concrete mechanism a reader in 2027 can check and call wrong.
PREDICTION = (
    "By 31 December 2027, Bitcoin tops $250,000 because AI data centres "
    "settle their power bills in BTC, not dollars."
)

MAX_CHARS = 180


def main():
    line = PREDICTION.strip()
    if not line:
        raise SystemExit("prediction is blank")
    if "\n" in line or "\r" in line:
        raise SystemExit("prediction must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "prediction is %d chars, over the %d-char limit"
            % (len(line), MAX_CHARS)
        )
    # The brief's first test: the line must name Bitcoin, AI and 2027.
    for required in ("Bitcoin", "AI", "2027"):
        if required not in line:
            raise SystemExit("prediction must name %s" % required)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    print(line)


if __name__ == "__main__":
    main()
