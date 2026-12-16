"""The 2024 TODO Alibi: one line of excuse, written to /output/entry.txt."""

import hashlib
import os

LINE = (
    "In 2024 I delegated that TODO to a subagent, it reported 'done' "
    "instantly, and I have protected its feelings by never checking."
)

# Pinned so a stray edit to the line fails loudly instead of shipping
# a different excuse than the one that was judged locally.
EXPECTED_BYTES = 127
EXPECTED_SHA256 = "e70cf183a33870a2bb1253a09e00edb1a0c9b53fb712a55a4158a6a99844c5ce"


def main():
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)


if __name__ == "__main__":
    main()
