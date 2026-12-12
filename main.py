"""One-line Yelp review from a dog, written for a make.fun bounty."""

import os

ENTRY = "2 stars. He bought a robot vacuum and called it my brother. Betrayal has a charging dock."


def pick_output_dir():
    """Prefer a writable /output mount; fall back to the working directory."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return os.getcwd()


def main():
    out_dir = pick_output_dir()
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
