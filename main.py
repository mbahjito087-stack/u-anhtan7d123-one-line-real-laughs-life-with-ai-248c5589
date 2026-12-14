import os

# Revised sharper: adds the role-reversal punchline — the human demoted to
# unpaid intern, kept around only for thumbs (typing/clicking captchas).
LINE = "My AI assistant knows my calendar, my passwords, and my excuses — at this point I'm just its unpaid intern with thumbs."


def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else os.path.join("output", "entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
