import os

# Green locally, red everywhere else: every quiet axis changed at once.
# Browser, language, network, identity — production picked all four.
TEXT = (
    "It works on my machine: I tested in Chrome, in English, on Wi-Fi, "
    "as myself — at 9:01 production chose Safari, German, "
    "a train tunnel and a stranger."
)


def main():
    assert 1 <= len(TEXT) <= 200, "excuse line must fit the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    try:
        os.chmod(out_dir, 0o755)
    except OSError:
        pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
