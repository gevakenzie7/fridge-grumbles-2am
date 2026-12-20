import os

ENTRY = (
    "2:07 AM, fifth visit: dinner didn't respawn and neither did the "
    "shredded cheese \u2014 you're just eating the evidence by hand."
)


def main():
    assert 1 <= len(ENTRY) <= 139, "entry must fit the 139 character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
