import os

# The fridge light, deadpan, on its four-hundredth night shift.
LINE = (
    "Cold meatloaf, 3 a.m.: 'jus' checking it's still good,' you mumble "
    "— blame Mochi the cat at breakfast; 400 night shifts in, "
    "you're my only regular."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
