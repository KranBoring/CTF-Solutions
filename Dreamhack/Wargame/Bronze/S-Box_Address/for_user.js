const sbox = require('./sbox')
const key = 'redacted'
const flag = 'B1N4RY{fake_flag}'

const ciphertext = flag.split('').map((c, i) => {
    const flag_sboxed = sbox[c.charCodeAt(0)]
    const key_sboxed = sbox[key[i % key.length].charCodeAt(0)]
    return sbox[flag_sboxed ^ key_sboxed]
})

console.log(ciphertext)
/* [
  233,  67, 254,  85,  46,  68,  18, 224,   3,  33,  99,
  140, 146, 114, 151, 176,  44,  89, 159,  76,  74, 232,
  186,  38, 168, 250, 105, 168, 198, 148, 252,  31, 106,
   33,  36, 254, 220, 235, 121,  46,  35,  41, 101,  81,
   41,  58,  23, 234,  44, 178,   0,  44, 251, 108, 104,
  176,  44,  50, 174,  95, 146, 187, 173, 222
] */