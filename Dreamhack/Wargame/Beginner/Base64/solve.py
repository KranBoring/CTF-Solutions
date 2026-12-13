from base64 import b64decode

data = open('flag.txt').read()
print(b64decode(data))