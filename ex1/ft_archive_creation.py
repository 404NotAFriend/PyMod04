#!/usr/bin/env python3
import sys


def recover_text(filename: str) -> None:
    print("=== Cyber Archives Recovery & Preservation ===")
    print()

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
        print()

        print("Transform data:")
        print("---")
        print()

        new_content = content.replace('\n', '#\n')
        if new_content and not new_content.endswith('#\n'):
            new_content += '#'

        print(new_content, end="")
        print()
        print("---")
        new_filename = input("Enter new file name (or empty): ")

        if new_filename == "":
            print("Not saving data.")
        else:
            print(f"Saving data to '{new_filename}'")
            new_filetext = open(new_filename, "w")
            new_filetext.write(new_content)
            new_filetext.close()
            print(f"Data saved in file '{new_filename}'.")

    except FileNotFoundError as e:
        print(f"Error opening file '{filename}': {e}")
    except PermissionError as e:
        print(f"Error opening file '{filename}': {e}")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
        return

    recover_text(sys.argv[1])


if __name__ == "__main__":
    main()
