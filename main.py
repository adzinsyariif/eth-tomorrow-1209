"""ETH Tomorrow call: write one sharp ETH call for the next trading day.

Deterministic, stdlib only, no network, no input files. The call text is
embedded here and written verbatim to /output/entry.txt.
"""

from pathlib import Path

# v3 (final) — "cuts rates by 25bp": cleaner grammar, cut size stays
# explicit; invalidation stays one exact price below the ~$1,430 market,
# on the correct side of a long call.
CALL = (
    "ETH climbs tomorrow after the Fed cuts rates by 25bp at 19:00 UTC today. "
    "Invalidated if ETH trades below $1,400.00."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = CALL.strip()
    assert 1 <= len(text) <= 240, f"call is {len(text)} chars, must be 1-240"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
