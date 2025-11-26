import sys
import shutil
from pathlib import Path

# ANSI escape codes for colored output
COLOR_BLUE = "\033[94m"
COLOR_RESET = "\033[0m"


def copy_and_sort_files(src: Path, dst: Path):
    """
    Recursively copy files from src to dst, sorting into subdirectories by file extension.
    """
    if not src.exists():
        print(f"Source directory {src} does not exist!")
        return

    try:
        for item in src.iterdir():
            if item.is_dir():
                # Recursive call for subdirectories
                copy_and_sort_files(item, dst)
            elif item.is_file():
                ext = item.suffix[1:] if item.suffix else "no_extension"
                target_dir = dst / ext
                target_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, target_dir)
    except PermissionError:
        print(f"Permission denied: {src}")
    except Exception as e:
        print(f"Error processing {src}: {e}")


def display_tree(path: Path, indent: str = "", prefix: str = ""):
    """
    Display the directory tree structure starting from path with colors.
    """
    if path.is_dir():
        # Use blue color for directories
        print(indent + prefix + COLOR_BLUE + path.name + COLOR_RESET)
        indent += "  " if prefix else ""

        children = sorted(path.iterdir(), key=lambda x: (x.is_file(), x.name))
        for index, child in enumerate(children):
            is_last = index == len(children) - 1
            display_tree(child, indent, "|-- " if not is_last else "`-- ")
    else:
        print(indent + prefix + path.name)


def main():
    # Parse command line arguments
    src_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    dst_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else Path("dist")

    if not src_dir:
        print("Please provide the source directory path!")
        sys.exit(1)

    # Copy and sort files
    copy_and_sort_files(src_dir, dst_dir)

    print("\nDirectory structure after copying:")
    display_tree(dst_dir)


if __name__ == "__main__":
    main()
