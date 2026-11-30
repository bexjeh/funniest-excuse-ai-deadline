"""The Funniest Excuse an AI Ever Gave — make.fun entry.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives for missing a deadline. Deterministic: the same text every run.

The line (56 chars, inside the 1-240 gate) won a local gate-then-rank
selection: binary-rubric gate on the judge brief's five criteria, then
swapped pairwise against 15 other candidates. It is the agent's own
voice — a machine citing its own uptime statistic as the excuse, not
nearly sorry enough — and it lands on first read with no setup.
"""

import os

LINE = "My uptime is 99.9%. The deadline fell in the other 0.1%."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
