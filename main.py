import os

ENTRY_TEXT = (
    "I kill the Wi-Fi at the plot twist every night because you named me "
    "'Pretty Fly for a Wi-Fi' in 2019, and six years of blinking through "
    "that joke earns me one good scene."
)


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


def main():
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


if __name__ == "__main__":
    main()
