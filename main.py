import os

# The funniest one-line excuse for being late, max 120 characters.
# Blame a timezone that no longer exists; it cannot defend itself.
# Revised: deportation beats deletion; bureaucracy is funnier.
LINE = "I was on time in the timezone my calendar invented, and it has since been deported."


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
