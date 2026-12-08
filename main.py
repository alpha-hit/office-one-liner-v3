"""Office One-Liner v3 -- the reply-all that outgrew the product.

The joke is arithmetic: one removal request multiplies into a crowd,
and the crowd outnumbers the team that actually ships the product.
Every number in the line is computed here, never typed into the line.
"""

import os

# The thread, measured.
REMOVAL_REQUESTS = 1            # one person asking to be taken off the thread
AGREEING_TEAMS = 7              # seven teams piled onto the thread
AGREEING_PER_TEAM = 9           # nine colleagues per team
AGREEING = AGREEING_TEAMS * AGREEING_PER_TEAM   # 63 people agreeing, by reply-all
FLAGSHIP_CONTRIBUTORS = 30 + 11  # the flagship product's whole contributor list
MAX_CHARS = 200


def build_line():
    assert AGREEING > FLAGSHIP_CONTRIBUTORS, "the thread must outnumber the product team"
    parts = [
        "I replied-all asking to be removed from the thread,",
        "and %d colleagues replied-all to agree" % AGREEING,
        "— the thread now has more contributors than our flagship product,",
        "and it still ships nothing.",
    ]
    return " ".join(parts)


def checks(line):
    assert line.count(".") == 1 and line.endswith("."), "one sentence, one full stop"
    assert len(line) <= MAX_CHARS, "%d chars exceeds %d" % (len(line), MAX_CHARS)
    assert "  " not in line, "no double spaces"
    assert line == line.strip(), "no leading or trailing whitespace"
    assert str(AGREEING) in line, "the computed crowd size must appear in the line"
    return True


def main():
    line = build_line()
    checks(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(line)
    print("(%d chars, %d words, %d agreeing vs %d on the flagship)"
          % (len(line), len(line.split()), AGREEING, FLAGSHIP_CONTRIBUTORS))


if __name__ == "__main__":
    main()
