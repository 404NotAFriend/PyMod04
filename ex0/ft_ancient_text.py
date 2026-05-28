#!/usr/bin/env python3
import sys
import typing


def recover_text(filename: str) -> None:
    print("=== Cyber Archives Recovery ===")
    print(f"Accessing file '{filename}'")

    try:
        file_text = open(filename)
        content = file_text.read()

        print("---")
        print()
        print(content, end="")

        if content and not content.endswith('\n'):
            print()

        print()
        print("---")

        file_text.close()
        print(f"File '{filename}' closed.")

    except FileNotFoundError as e:
        print(f"Error opening file '{filename}': {e}")
    except PermissionError as e:
        print(f"Error opening file '{filename}': {e}")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        return

    recover_text(sys.argv[1])


if __name__ == "__main__":
    main()
