#!/usr/bin/env python3
from pathlib import Path
from re import search

def main() -> None:
    for file_path in sorted(Path('papers').glob('*.txt')):
        data = file_path.read_text()
        if (search(r'([#&\!|/$*\s]+)',data)) is None:
            print(data)


if __name__ == "__main__":
    main()
