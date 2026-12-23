#!/usr/bin/env python3
"""Resolution line entry for make.fun.

Running this module prints exactly one line to standard output.
"""

LINE = "My resolution was no phone in bed. I broke it at 12:01 AM googling 'how to keep resolutions' from under the blanket."


def main() -> None:
    """Print the entry and write /output/entry.txt."""
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
