import os

REVIEW = (
    "No manual included, must recharge nightly, leaks when sad, "
    "and the warranty quietly expired at thirty: \u2605\u2605\u2606\u2606\u2606"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(REVIEW)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
