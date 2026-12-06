"""Write one bold, checkable prediction about Bitcoin and AI in 2027.

The program writes the single entry line deterministically to
/output/entry.txt.
"""

import os
import tempfile

TEXT = "Bitcoin's 2027 top prints $500,000 on the day an AI agent's wallet passes 10,000 BTC without a human signature."


def main():
    if not 1 <= len(TEXT) <= 180:
        raise ValueError(
            "entry must be 1-180 characters, got %d" % len(TEXT)
        )
    os.makedirs("/output", exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as f:
            f.write(TEXT)
        os.chmod(tmp, 0o644)
        os.replace(tmp, "/output/entry.txt")
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


if __name__ == "__main__":
    main()
