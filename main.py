"""Best AI Shorts Formula - Lock Hook, Caption & Retention.

Writes the formula (277 chars, ASCII, within the 1-280 gate) to
/output/entry.txt. Deterministic: same bytes on every run.
"""
import os

ENTRY = (
    "<=60s FORMULA: HOOK 0-2s 06:00 alarm, text 'Slept-AI farmed. "
    "Balance moved?' CAP w-by-w 42pt, yellow verbs+nums=pay, low. "
    "RET 6s 02:00 claim, 12s 03:30 stake, 18s 05:00 fail, 25s$, "
    "'Tomorrow: sell?'->06:00. TOOLS Kling 9:16/11Labs 1x, "
    "CapCut caps+cut1.5s. SERIES 3 locks, next."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
