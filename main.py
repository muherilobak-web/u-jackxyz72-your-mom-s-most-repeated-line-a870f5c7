import os


def main():
    line = "PULANG JAM BERAPA? JANGAN LUPA MAKAN, NANTI SAKIT LAGI!!"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
