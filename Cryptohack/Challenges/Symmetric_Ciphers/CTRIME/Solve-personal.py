from CTF_Crypto_Attack.Util import BaseHttpOracle
from CTF_Crypto_Attack.Symmetric import compression_oracle

class Oracle(BaseHttpOracle):
    def get_length(self, plaintext):
        return len(bytes.fromhex(self.get_json(plaintext.hex())['ciphertext']))

def main():
    oracle = Oracle("https://aes.cryptohack.org/ctrime/encrypt/", 256)
    flag = compression_oracle(
        oracle=oracle,
        known_prefix=b"crypto{",
        suffix=b"}",
        max_workers=256
    )
    print(flag)

if __name__ == '__main__':
    main()