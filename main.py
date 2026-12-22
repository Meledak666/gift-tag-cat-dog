"""A gift tag with a grievance."""

TAG = "To: Dad. From: the 7 a.m. alarm he set for everyone else. Merry Christmas - snooze is inside."


def tag_text():
    return TAG


if __name__ == "__main__":
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(tag_text())
