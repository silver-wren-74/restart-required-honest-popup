import os

# Revision 4: name the exact time Maya asked for the screen-share
# (9:04) for vivid specificity; keep the admitted timing and the
# social-consequence ending. 112 chars, inside the 199 gate.
LINE = (
    "Restarting in 10s: I waited for Maya's 9:04 screen-share, tab 40, "
    "and your unsaved deck — tell Maya it died brave."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
