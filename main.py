import os

ENTRY = (
    "At 12% I'm not dying, I'm rationing: no meetings, no maps, "
    "just enough left to light the flashlight you opened by accident."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
