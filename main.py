"""Santa's Funniest Excuse for the Wrong Gift.

Writes one funny English line to the output directory:
Santa himself, cheerful and flustered from his sleigh, excusing
a wrong delivery.
"""

import os
from pathlib import Path


def main() -> None:
    # Joke choice: "Ho ho—oops!" gives Santa's voice and the mistake
    # in the first three words, blaming Rudolph's glowing nose for
    # glitching the GPS feels like a flustered shout from the sleigh,
    # and the final twist swaps the gifts: Grinch gets socks, you
    # get his coal.
    line = (
        "Ho ho—oops! Sorry, kiddo, Rudolph's nose glitched my GPS, "
        "so the Grinch got your socks and you got his coal!"
    )

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out = Path(output_dir) / "entry.txt"
    elif Path("/output").exists():
        out = Path("/output/entry.txt")
    else:
        out = Path("./output/entry.txt")

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
