import os

LINE = (
    "WHY IS THIS IN THE FAMILY CHAT. ANYWAY DAD SNEEZED HIS TEETH "
    "INTO THE SOUP AND IS FISHING WITH A SPOON. COME. - MOM"
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
