import os

LINE = "My codebase is a Jenga tower held together by TODO comments, one magic number nobody dares touch, and a function named fixFinalFINAL2 that now runs payroll."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
