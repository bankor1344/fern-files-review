import os

TEXT = (
    "Annual review: exceeds expectations in apologising, meets expectations "
    "in rotating me toward light, needs urgent improvement in watering; two "
    "yellow leaves have already resigned."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
