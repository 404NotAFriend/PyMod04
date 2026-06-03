#!/usr/bin/env python3


def secure_archive(filename: str, mode=None, content=None) -> tuple[bool, str]:
    try:
        if mode == "read" or mode is None:
            with open(filename) as file_text:
                file_content = file_text.read()
                return (True, file_content)
        elif mode == "write":
            with open(filename, "w") as file_text:
                file_text.write(content)
                return (True, "Content successfully written to file")
        else:
            return (False, f"Invalid mode: {mode}")
    except Exception as e:
        return (False, str(e))


def main() -> None:
    print("=== Cyber Archives Security ===")

    print("\nUsing 'secure_archive' to read from a nonexistent file:")
    result = secure_archive("/not/existing/file")
    print(result)

    print("\nUsing 'secure_archive' to read from an inaccessible file:")
    result = secure_archive("/etc/master.passwd")
    print(result)

    print("\nUsing 'secure_archive' to read from a regular file:")
    result = secure_archive("ancient_fragment.txt")
    print(result)

    print("\nUsing 'secure_archive' to write previous content to a new file:")
    if result[0]:  # If previous read was successful
        write_result = secure_archive("new_fragment.txt", "write", result[1])
        print(write_result)
    else:
        print("Cannot write - previous read failed")


if __name__ == "__main__":
    main()
