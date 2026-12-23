import os

PROMPT = (
    "[subject], as found not arranged, eye-level, grey window light, "
    "plain plaster, one fingerprint in sill dust"
)
DETAIL = "one fingerprint in sill dust"


def main():
    text = PROMPT + "\n" + DETAIL
    assert 1 <= len(text) <= 140
    assert len(text.splitlines()) == 2
    assert DETAIL in PROMPT
    for banned in ("beautiful", "stunning", "realistic", "8k", "masterpiece"):
        assert banned not in text.lower()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
