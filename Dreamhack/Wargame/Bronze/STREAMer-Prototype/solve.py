from cipher import STREAM
from more_itertools import first_true

def main():
    cipher = bytes.fromhex("3cef03c64ac240c349971d9e4c951cc14ec4199f409249c21e964ac540c540944f901c934cc240934d96419f4b9e4d9f1cc41dc61dc34e9219c31bc11a914f9141c61ada")
    cands = (STREAM(seed, 16).decrypt(cipher) for seed in range(2**16))
    print(first_true(cands, pred=lambda p: p.startswith(b"DH{")))
    
if __name__ == '__main__':
    main()