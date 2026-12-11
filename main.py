import os

# Revision 3 (after kit check): "waited for" makes the popup admit it
# deliberately timed the restart for the worst moment — the honesty
# is the joke. Still ~100 chars, ends on telling Maya.
LINE = (
    "Restart in 10s: I waited for Maya's screen-share, tab 40, and "
    "your unsaved deck — tell her it died brave."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
