import os

ENTRY = (
    "I kill the Wi-Fi at the plot twist every night because you named me "
    "'Pretty Fly for a Wi-Fi' in 2019, and six years of blinking through "
    "that joke earns me one good scene."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
