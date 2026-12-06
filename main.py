"""Bitcoin Closing Price on 7 December — make.fun entry.

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one exact BTC price in USD for the Binance BTC/USDT daily close on
7 December 2026 (the close at 00:00 UTC 8 Dec 2026), plus one sentence
of reasoning.

Deterministic: no network, no clock, no randomness. The call itself is
two constants at the top, so it is easy to change.

The number comes from the SMC m15 read at 20:13 WIB 6 Dec 2026:
BTC live 46,469, previous-day high 45,888, bullish 15-minute BOS at
19:15 (close 45,762.5 breaking the 45,379.9 high of 18:00), market
rally with all four pairs above their previous-day high. The call is
a retest of the broken 24-hour high as support.
"""
import os
from pathlib import Path

# --- The call (edit these two constants to change the entry) ---
BTC_PRICE_USD = 45888
REASON = (
    "BTC retests the 45,888 24-hour high as support after the bullish "
    "15-minute BOS above 45,380 holds."
)

TEXT = (
    f"Binance BTC/USDT daily close, 00:00 UTC 8 Dec 2026: "
    f"${BTC_PRICE_USD:,}. {REASON}"
)


# The bounty scores one short text: one price plus one reason.
# Fail loudly instead of submitting an empty or over-long entry.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 240


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    # Read it back and confirm what was written is exactly the text.
    written = target.read_text(encoding="utf-8")
    assert written == TEXT, "entry.txt does not match the validated text"
    print(TEXT)
    print(f"chars: {len(TEXT)}")


if __name__ == "__main__":
    main()
