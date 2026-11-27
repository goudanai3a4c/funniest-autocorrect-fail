import os

FIRST = "Sorry Pastor, I can't make it to church Sunday: I have an explosive diorama due Monday. "
SECOND = "DIARRHEA. I meant diarrhea. Please pray for me."
MESSAGE = "".join((FIRST, SECOND))


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
