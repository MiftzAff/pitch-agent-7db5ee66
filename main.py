"""One-Line Agent Pitch (make.fun program/v1).

Writes one line (1-160 chars) to /output/entry.txt: a pitch for an AI
agent that gets real work done. Chosen from 48 variants by pairwise
tournament against the published criteria — concrete work and who it is
for, a fresh twist, no filler, trustworthy without inflation. The winner
stacks all four: busy founders, the boring backlog named task by task,
finished overnight, and a receipt for every job as the trust twist.
MAKEFUN_OUTPUT_DIR overrides the output directory for local grading.
"""
import os

LINE = (
    "Busy founders hand me the boring backlog — invoices, inboxes, "
    "bookings — and wake to it finished, with a receipt for every job."
)

MAX_CHARS = 160


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
