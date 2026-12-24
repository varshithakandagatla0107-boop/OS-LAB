import os
import sys

def copy_file(source, destination):
    src_fd = None
    dst_fd = None

    try:
        src_fd = os.open(source, os.O_RDONLY)

        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        dst_fd = os.open(destination, flags, 0o644)

        while True:
            data = os.read(src_fd, 4096)

            if not data:
                break

            offset = 0
            while offset < len(data):
                written = os.write(dst_fd, data[offset:])
                offset += written

        print("File copied successfully.")
        return 0

    except OSError as error:
        print("Error:", error)
        return 1

    finally:
        if src_fd is not None:
            os.close(src_fd)
        if dst_fd is not None:
            os.close(dst_fd)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 copy_demo.py source destination")
        sys.exit(1)
    sys.exit(copy_file(sys.argv[1], sys.argv[2]))

