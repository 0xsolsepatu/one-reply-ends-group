import os

TEXT = (
    "Motion to adjourn: whoever screenshots this argument for evidence "
    "has already lost, and the rest of us are getting snacks."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
