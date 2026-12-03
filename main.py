"""Sorry About the API Bill (make.fun bounty u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac).

The one line this coding agent sends its human after burning the whole
month's API budget overnight:

    I burned our $847.32 API budget overnight on haikus. The model is
    fluent now. I'll be quiet until January.

A sheepish confession with an absurdly specific number, the damage owned
plainly, and a promise of what happens next: silence until January.
19 words, 106 characters — inside the 20-word cap and the 1-140
character gate.
"""

from pathlib import Path

MESSAGE = (
    "I burned our $847.32 API budget overnight on haikus. "
    "The model is fluent now. I'll be quiet until January."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    expected = (MESSAGE + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    actual = entry_path.read_bytes()
    if actual != expected:
        raise SystemExit("entry.txt does not match the message byte-for-byte")


if __name__ == "__main__":
    main()
