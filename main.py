import os

# Revision 2: cut to ~100 chars, end on an action with a social
# consequence (tell Maya) instead of explaining the joke.
LINE = (
    "Restart in 10s: I picked Maya's screen-share, tab 40, and your "
    "unsaved deck — tell her it died brave."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
