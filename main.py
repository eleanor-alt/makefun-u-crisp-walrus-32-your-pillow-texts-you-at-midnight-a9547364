import os


def main():
    line = "Midnight update: you drooled on me, hugged me for hours, and you'll still blame me for the neck pain."
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
