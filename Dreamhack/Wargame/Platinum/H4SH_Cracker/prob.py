import signal
import sys
from Crypto.Util.number import *
from Crypto.Hash import keccak
from hashlib import sha256

def handle_signal(signum, frame):
    print("timeout !")
    exit()

def init():
    sys.stderr = sys.stdout
    signal.signal(signal.SIGALRM, handle_signal)
    signal.alarm(10)

def crc1024(message):
    MODULO = 0xb75e1ba055dff6fdc2e57c7d468a0421832acc0e0833d342ff857d2ce5955c09f515fe7759acb74ba0d1dd1d73156a7f3b5485db12ab8688f2cfd84de9898230234809a024f5282641785ca8b61b72439f63cb170932f5ad42987f314117da2170d9fd602081b862fc3be5fe0d2dd27664911938d52a5f20371bbe7d223436ad
    C = (1 << 1024) - 1
    
    crc = C
    for m in message:
        for _ in range(8):
            crc = ((crc ^ m) >> 1) ^ (MODULO if ((crc ^ m) & 1) else 0)
    return long_to_bytes(crc ^ C)

init()

st = set()
for i in range(10):
    print(f'round {i + 1}')
    a = crc1024(bytes.fromhex(input('>> ')))
    b = crc1024(bytes.fromhex(input('>> ')))
    assert a != b and (a not in st) and (b not in st)
    st |= {a, b}
    
    sha3 = keccak.new(digest_bits=256).update(a).digest()
    sha2 = sha256(b).digest()
    assert sha2 != sha3 and (sha3 not in st) and (sha2 not in st)
    st |= {sha3, sha2}
    
    assert bytes_to_long(sha3[:7]) == bytes_to_long(sha2[-10:]) == 0
    
with open('flag', 'r') as f:
    FLAG = f.read()
print(FLAG)