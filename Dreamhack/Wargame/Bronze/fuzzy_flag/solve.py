#!/usr/bin/env python3
from contextlib import suppress

from pwn import remote, context
from ast import literal_eval

#context.log_level = 'error'

def main() -> None:
    min_list = [255] * 185
    for _ in range(350):
        try:
            io = remote("host3.dreamhack.games", 19063)
        except Exception:
            continue
        cur_list = literal_eval(io.recvline().strip().decode())
        io.close()
        for i in range(len(cur_list)):
            min_list[i] = min(min_list[i], cur_list[i])
        with suppress(Exception):
            print(bytes(min_list).decode())  
if __name__ == "__main__":
    main()
