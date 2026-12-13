#!/usr/bin/env python3

def main() -> None:
    data = open('your_did_it.png', 'rb').read()
    new_data = b'\x89\x50\x4e\x47\x0d\x0a\x1a\x0a\x00\x00\x00\x0d' + data[12:]
    with open('flag.png', 'wb') as f:
        f.write(new_data)
if __name__ == "__main__":
    main()
