#!/usr/bin/env python3

def main() -> None:
    data = open('Ninja-and-Prince-Genji-Ukiyoe-Utagawa-Kunisada.flag.png', 'rb').read()
    with open('flag.png', 'wb') as f:
        f.write(data[::-1])

if __name__ == "__main__":
    main()
