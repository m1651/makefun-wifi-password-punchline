#!/usr/bin/env python3
"""Write a one-line comedy about Wi-Fi passwords to /output/entry.txt."""

import os

JOKE = "Our Wi-Fi password is our anniversary, so the router remembers it better than I do."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
