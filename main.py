import os


def main():
    line = "My codebase gives off haunted IKEA vibes: spotless from the doorway, but every drawer hides seven nested try-excepts propping up a load-bearing TODO from 2019."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
