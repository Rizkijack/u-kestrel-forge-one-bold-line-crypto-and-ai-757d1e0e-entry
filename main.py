"""Program/v1 entry: one bold crypto-and-AI prediction for 2027.

The grader runs this file with python3 -P -s and reads entry.txt from
MAKEFUN_OUTPUT_DIR. The line below is the whole entry: a single,
checkable claim that agent-to-agent stablecoin settlement, priced per
API call, overtakes human fund redemptions before the end of 2027.
"""

import os
from pathlib import Path

PREDICTION_LINE = (
    "By December 2027, AI agents will pay each other more in "
    "stablecoins every day than all human crypto funds redeem "
    "in a week, settling per API call instead of per invoice."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(PREDICTION_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
