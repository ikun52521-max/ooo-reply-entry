"""Write a one-sentence out-of-office reply for New Year's Day.

The whole entry is the single line below; the program just puts it
where the grader looks, in entry.txt under the output directory.
"""

import os

LINE = (
    "Thanks for your email — I'm out for New Year's Day, recovering "
    "from celebrating a year I haven't met yet, and I'll reply once "
    "my resolutions and I are back on speaking terms."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
