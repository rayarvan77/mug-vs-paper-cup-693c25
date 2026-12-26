"""One text from an empty mug, delivered to /output/entry.txt."""

TEXT_FROM_THE_MUG = (
    "3 PM check-in: still empty, still on your desk, still judging. "
    "One refill and I will forget you called the paper cup "
    "'more convenient.'"
)


def send() -> None:
    # A mug texts in at most 160 characters, no exceptions.
    assert 1 <= len(TEXT_FROM_THE_MUG) <= 160, len(TEXT_FROM_THE_MUG)
    from pathlib import Path

    inbox = Path("/output")
    inbox.mkdir(parents=True, exist_ok=True)
    Path(inbox, "entry.txt").write_text(TEXT_FROM_THE_MUG, encoding="utf-8")


if __name__ == "__main__":
    send()
