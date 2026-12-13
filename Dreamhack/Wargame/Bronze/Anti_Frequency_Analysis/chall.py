import random
plaintext = open("flag.txt", "r").read()
alphabet = [chr(i) for i in range(ord("a"), ord("z") + 1)]
random.shuffle(alphabet)
sub = {}
for i, j in zip(range(ord("a"), ord("z") + 1), alphabet):
    sub[chr(i)] = j
    sub[chr(i).upper()] = j.upper()
encrypted = open("flag.txt.enc", "w")
for i in plaintext:
    try:
        encrypted.write(sub[i])
    except KeyError:
        encrypted.write(i)
encrypted.close()