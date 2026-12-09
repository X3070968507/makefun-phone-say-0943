import os

# Fixed entry text, revised in the phone's own voice.

ENTRY = "You call me smart, then use me as a flashlight to find the phone you are holding."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
