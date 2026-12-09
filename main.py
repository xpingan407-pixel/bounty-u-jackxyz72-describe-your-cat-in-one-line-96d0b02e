from hashlib import sha256
from pathlib import Path

LINE = "She has one ear folded like a broken envelope, drinks only from the bathtub tap, and once brought me a moth, alive, as rent."


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("LINE must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("LINE must not contain a newline")
    if not 1 <= len(text) <= 200:
        raise ValueError("LINE must contain between 1 and 200 characters")


def main() -> None:
    validate(LINE)

    data = LINE.encode("utf-8")
    # Prefer the absolute destination; create its parent and write the UTF-8 bytes.
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    except OSError:
        # If /output is unavailable (for example, due to permissions), fall back
        # to the relative output/entry.txt path in the current working directory.
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)

    # Report the payload size on stderr as well as the existing summary on stdout.
    import sys
    print(f"Bytes written: {len(data)}", file=sys.stderr)

    print(f"Characters: {len(LINE)}")
    print(f"Bytes: {len(data)}")
    print(f"SHA-256: {sha256(data).hexdigest()}")


if __name__ == "__main__":
    main()
