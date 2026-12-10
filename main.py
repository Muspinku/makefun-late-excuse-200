import os

ENTRY = "My laptop updated itself at 8:59 and then asked me to rate the experience."
ENTRY_CHAR_COUNT = 74

def main():
    assert len(ENTRY) == ENTRY_CHAR_COUNT, "entry length drifted"
    if not ENTRY.strip() or len(ENTRY) > 200 or "\n" in ENTRY:
        raise ValueError("invalid entry")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        saved = f.read()
    if saved != ENTRY or len(saved.splitlines()) != 1:
        raise ValueError("read-back mismatch")

main()
