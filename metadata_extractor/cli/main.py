import argparse
import json
import sys
from pathlib import Path

from metadata_extractor.pipeline import process_file
from typing import Optional,Set

def iter_files(
    root: Path,
    recursive: bool,
    follow_symlinks: bool,
    extensions: Optional[Set[str]],
):
    if root.is_file():
        yield root
        return

    if recursive:
        for path in root.rglob("*"):
            if not path.is_file():
                continue
            if not follow_symlinks and path.is_symlink():
                continue
            if extensions and path.suffix.lower().lstrip(".") not in extensions:
                continue
            yield path
    else:
        for path in root.iterdir():
            if path.is_file():
                yield path


def main():
    parser = argparse.ArgumentParser(
        prog="metax",
        description="Forensic-safe metadata extraction tool",
    )

    parser.add_argument("--input", required=True, help="File or directory path")
    parser.add_argument("--recursive", action="store_true")
    parser.add_argument("--follow-symlinks", action="store_true")
    parser.add_argument("--file-types", help="Comma-separated extensions (jpg,png,pdf)")
    parser.add_argument("--format", default="json", choices=["json"])
    parser.add_argument("--pretty", action="store_true")
    parser.add_argument("--output", help="Output file path")
    parser.add_argument("--verbose", action="store_true")

    args = parser.parse_args()

    root = Path(args.input)
    if not root.exists():
        sys.exit(f"Input path does not exist: {root}")

    extensions = (
        set(ext.strip().lower() for ext in args.file_types.split(","))
        if args.file_types
        else None
    )

    results = []

    for file_path in iter_files(
        root,
        recursive=args.recursive,
        follow_symlinks=args.follow_symlinks,
        extensions=extensions,
    ):
        try:
            result = process_file(file_path)
            result["file_path"] = str(file_path)
            results.append(result)
        except Exception as e:
            if args.verbose:
                print(f"[ERROR] {file_path}: {e}", file=sys.stderr)

    indent = 2 if args.pretty else None
    output = json.dumps(results, indent=indent)

    if args.output:
        Path(args.output).write_text(output, encoding="utf-8")
    else:
        print(output)


if __name__ == "__main__":
    main()
