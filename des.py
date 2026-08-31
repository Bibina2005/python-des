
# ---------------------------------------------------------------------------
# DES tables
# ---------------------------------------------------------------------------

IP = [
    58, 50, 42, 34, 26, 18, 10, 2,
    60, 52, 44, 36, 28, 20, 12, 4,
    62, 54, 46, 38, 30, 22, 14, 6,
    64, 56, 48, 40, 32, 24, 16, 8,
    57, 49, 41, 33, 25, 17, 9, 1,
    59, 51, 43, 35, 27, 19, 11, 3,
    61, 53, 45, 37, 29, 21, 13, 5,
    63, 55, 47, 39, 31, 23, 15, 7,
]

FP = [
    40, 8, 48, 16, 56, 24, 64, 32,
    39, 7, 47, 15, 55, 23, 63, 31,
    38, 6, 46, 14, 54, 22, 62, 30,
    37, 5, 45, 13, 53, 21, 61, 29,
    36, 4, 44, 12, 52, 20, 60, 28,
    35, 3, 43, 11, 51, 19, 59, 27,
    34, 2, 42, 10, 50, 18, 58, 26,
    33, 1, 41, 9, 49, 17, 57, 25,
]

E = [
    32, 1, 2, 3, 4, 5,
    4, 5, 6, 7, 8, 9,
    8, 9, 10, 11, 12, 13,
    12, 13, 14, 15, 16, 17,
    16, 17, 18, 19, 20, 21,
    20, 21, 22, 23, 24, 25,
    24, 25, 26, 27, 28, 29,
    28, 29, 30, 31, 32, 1,
]

P = [
    16, 7, 20, 21,
    29, 12, 28, 17,
    1, 15, 23, 26,
    5, 18, 31, 10,
    2, 8, 24, 14,
    32, 27, 3, 9,
    19, 13, 30, 6,
    22, 11, 4, 25,
]

PC1 = [
    57, 49, 41, 33, 25, 17, 9,
    1, 58, 50, 42, 34, 26, 18,
    10, 2, 59, 51, 43, 35, 27,
    19, 11, 3, 60, 52, 44, 36,
    63, 55, 47, 39, 31, 23, 15,
    7, 62, 54, 46, 38, 30, 22,
    14, 6, 61, 53, 45, 37, 29,
    21, 13, 5, 28, 20, 12, 4,
]

PC2 = [
    14, 17, 11, 24, 1, 5,
    3, 28, 15, 6, 21, 10,
    23, 19, 12, 4, 26, 8,
    16, 7, 27, 20, 13, 2,
    41, 52, 31, 37, 47, 55,
    30, 40, 51, 45, 33, 48,
    44, 49, 39, 56, 34, 53,
    46, 42, 50, 36, 29, 32,
]

SHIFTS = [
    1, 1, 2, 2, 2, 2, 2, 2,
    1, 2, 2, 2, 2, 2, 2, 1,
]

SBOXES = [
    [
        [14, 4, 13, 1, 2, 15, 11, 8, 3, 10, 6, 12, 5, 9, 0, 7],
        [0, 15, 7, 4, 14, 2, 13, 1, 10, 6, 12, 11, 9, 5, 3, 8],
        [4, 1, 14, 8, 13, 6, 2, 11, 15, 12, 9, 7, 3, 10, 5, 0],
        [15, 12, 8, 2, 4, 9, 1, 7, 5, 11, 3, 14, 10, 0, 6, 13],
    ],
    [
        [15, 1, 8, 14, 6, 11, 3, 4, 9, 7, 2, 13, 12, 0, 5, 10],
        [3, 13, 4, 7, 15, 2, 8, 14, 12, 0, 1, 10, 6, 9, 11, 5],
        [0, 14, 7, 11, 10, 4, 13, 1, 5, 8, 12, 6, 9, 3, 2, 15],
        [13, 8, 10, 1, 3, 15, 4, 2, 11, 6, 7, 12, 0, 5, 14, 9],
    ],
    [
        [10, 0, 9, 14, 6, 3, 15, 5, 1, 13, 12, 7, 11, 4, 2, 8],
        [13, 7, 0, 9, 3, 4, 6, 10, 2, 8, 5, 14, 12, 11, 15, 1],
        [13, 6, 4, 9, 8, 15, 3, 0, 11, 1, 2, 12, 5, 10, 14, 7],
        [1, 10, 13, 0, 6, 9, 8, 7, 4, 15, 14, 3, 11, 5, 2, 12],
    ],
    [
        [7, 13, 14, 3, 0, 6, 9, 10, 1, 2, 8, 5, 11, 12, 4, 15],
        [13, 8, 11, 5, 6, 15, 0, 3, 4, 7, 2, 12, 1, 10, 14, 9],
        [10, 6, 9, 0, 12, 11, 7, 13, 15, 1, 3, 14, 5, 2, 8, 4],
        [3, 15, 0, 6, 10, 1, 13, 8, 9, 4, 5, 11, 12, 7, 2, 14],
    ],
    [
        [2, 12, 4, 1, 7, 10, 11, 6, 8, 5, 3, 15, 13, 0, 14, 9],
        [14, 11, 2, 12, 4, 7, 13, 1, 5, 0, 15, 10, 3, 9, 8, 6],
        [4, 2, 1, 11, 10, 13, 7, 8, 15, 9, 12, 5, 6, 3, 0, 14],
        [11, 8, 12, 7, 1, 14, 2, 13, 6, 15, 0, 9, 10, 4, 5, 3],
    ],
    [
        [12, 1, 10, 15, 9, 2, 6, 8, 0, 13, 3, 4, 14, 7, 5, 11],
        [10, 15, 4, 2, 7, 12, 9, 5, 6, 1, 13, 14, 0, 11, 3, 8],
        [9, 14, 15, 5, 2, 8, 12, 3, 7, 0, 4, 10, 1, 13, 11, 6],
        [4, 3, 2, 12, 9, 5, 15, 10, 11, 14, 1, 7, 6, 0, 8, 13],
    ],
    [
        [4, 11, 2, 14, 15, 0, 8, 13, 3, 12, 9, 7, 5, 10, 6, 1],
        [13, 0, 11, 7, 4, 9, 1, 10, 14, 3, 5, 12, 2, 15, 8, 6],
        [1, 4, 11, 13, 12, 3, 7, 14, 10, 15, 6, 8, 0, 5, 9, 2],
        [6, 11, 13, 8, 1, 4, 10, 7, 9, 5, 0, 15, 14, 2, 3, 12],
    ],
    [
        [13, 2, 8, 4, 6, 15, 11, 1, 10, 9, 3, 14, 5, 0, 12, 7],
        [1, 15, 13, 8, 10, 3, 7, 4, 12, 5, 6, 11, 0, 14, 9, 2],
        [7, 11, 4, 1, 9, 12, 14, 2, 0, 6, 10, 13, 15, 3, 5, 8],
        [2, 1, 14, 7, 4, 10, 8, 13, 15, 12, 9, 0, 3, 5, 6, 11],
    ],
]


# ---------------------------------------------------------------------------
# Utility functions
# ---------------------------------------------------------------------------

def _permute(block, table, input_bits):
    """Apply a DES permutation table."""
    result = 0

    for position in table:
        result <<= 1
        result |= (block >> (input_bits - position)) & 1

    return result


def _left_rotate(value, shifts, width):
    """Circular left rotation."""
    mask = (1 << width) - 1
    return ((value << shifts) | (value >> (width - shifts))) & mask


def _xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


# ---------------------------------------------------------------------------
# Key schedule
# ---------------------------------------------------------------------------

def _generate_subkeys(key):
    """Generate the sixteen 48-bit DES round keys."""

    key_int = int.from_bytes(key, "big")

    # Remove parity bits and apply PC-1.
    permuted = _permute(key_int, PC1, 64)

    c = permuted >> 28
    d = permuted & ((1 << 28) - 1)

    subkeys = []

    for shift in SHIFTS:
        c = _left_rotate(c, shift, 28)
        d = _left_rotate(d, shift, 28)

        combined = (c << 28) | d

        subkey = _permute(combined, PC2, 56)
        subkeys.append(subkey)

    return subkeys


# ---------------------------------------------------------------------------
# Feistel function
# ---------------------------------------------------------------------------

def _feistel(right, subkey):
    """DES F-function: expansion -> XOR -> S-boxes -> permutation."""

    # Expand 32 bits -> 48 bits.
    expanded = _permute(right, E, 32)

    # XOR with round key.
    x = expanded ^ subkey

    # Eight S-boxes, each consuming 6 bits and producing 4 bits.
    sbox_output = 0

    for i in range(8):
        six_bits = (x >> (42 - 6 * i)) & 0x3F

        # DES row = first and last bit.
        row = ((six_bits >> 4) & 0x2) | (six_bits & 0x1)

        # DES column = middle four bits.
        column = (six_bits >> 1) & 0xF

        value = SBOXES[i][row][column]

        sbox_output = (sbox_output << 4) | value

    # P permutation.
    return _permute(sbox_output, P, 32)


# ---------------------------------------------------------------------------
# Single DES block
# ---------------------------------------------------------------------------

def _crypt_block(block, subkeys):
    """Encrypt/decrypt one 8-byte block."""

    value = int.from_bytes(block, "big")

    # Initial permutation.
    value = _permute(value, IP, 64)

    left = value >> 32
    right = value & 0xFFFFFFFF

    # 16 Feistel rounds.
    for subkey in subkeys:
        left, right = right, left ^ _feistel(right, subkey)

    # Swap halves before the final permutation.
    preoutput = (right << 32) | left

    # Final permutation.
    output = _permute(preoutput, FP, 64)

    return output.to_bytes(8, "big")


class DES:
    """
    Single DES cipher.

    key must be exactly 8 bytes.

    DES keys contain 64 bits, but every eighth bit is a parity bit,
    leaving 56 effective key bits.
    """

    BLOCK_SIZE = 8

    def __init__(self, key):
        if not isinstance(key, bytes):
            raise TypeError("key must be bytes")

        if len(key) != 8:
            raise ValueError("DES key must be exactly 8 bytes")

        self.key = key
        self._subkeys = _generate_subkeys(key)

    def encrypt_block(self, block):
        """Encrypt exactly one 8-byte block."""

        if not isinstance(block, bytes):
            raise TypeError("block must be bytes")

        if len(block) != 8:
            raise ValueError("DES block must be exactly 8 bytes")

        return _crypt_block(block, self._subkeys)

    def decrypt_block(self, block):
        """Decrypt exactly one 8-byte block."""

        if not isinstance(block, bytes):
            raise TypeError("block must be bytes")

        if len(block) != 8:
            raise ValueError("DES block must be exactly 8 bytes")

        # DES decryption uses the same algorithm with reversed keys.
        return _crypt_block(block, self._subkeys[::-1])

    # -----------------------------------------------------------------------
    # ECB
    # -----------------------------------------------------------------------

    def encrypt_ecb(self, data):
        """Encrypt data using ECB with PKCS#7-style padding."""

        padded = _pad(data, 8)

        return b"".join(
            self.encrypt_block(padded[i:i + 8])
            for i in range(0, len(padded), 8)
        )

    def decrypt_ecb(self, data):
        """Decrypt ECB data and remove padding."""

        if len(data) == 0 or len(data) % 8 != 0:
            raise ValueError("ECB ciphertext length must be a non-zero multiple of 8")

        plaintext = b"".join(
            self.decrypt_block(data[i:i + 8])
            for i in range(0, len(data), 8)
        )

        return _unpad(plaintext, 8)

    # -----------------------------------------------------------------------
    # CBC
    # -----------------------------------------------------------------------

    def encrypt_cbc(self, data, iv):
        """Encrypt data using CBC with PKCS#7-style padding."""

        if not isinstance(iv, bytes):
            raise TypeError("iv must be bytes")

        if len(iv) != 8:
            raise ValueError("DES CBC IV must be exactly 8 bytes")

        padded = _pad(data, 8)

        result = bytearray()
        previous = iv

        for i in range(0, len(padded), 8):
            block = padded[i:i + 8]

            block = _xor_bytes(block, previous)
            encrypted = self.encrypt_block(block)

            result.extend(encrypted)
            previous = encrypted

        return bytes(result)

    def decrypt_cbc(self, data, iv):
        """Decrypt CBC data and remove padding."""

        if not isinstance(iv, bytes):
            raise TypeError("iv must be bytes")

        if len(iv) != 8:
            raise ValueError("DES CBC IV must be exactly 8 bytes")

        if len(data) == 0 or len(data) % 8 != 0:
            raise ValueError("CBC ciphertext length must be a non-zero multiple of 8")

        result = bytearray()
        previous = iv

        for i in range(0, len(data), 8):
            block = data[i:i + 8]

            decrypted = self.decrypt_block(block)
            plaintext = _xor_bytes(decrypted, previous)

            result.extend(plaintext)
            previous = block

        return _unpad(bytes(result), 8)


# ---------------------------------------------------------------------------
# Padding
# ---------------------------------------------------------------------------

def _pad(data, block_size):
    """PKCS#7-style padding."""

    if not isinstance(data, bytes):
        raise TypeError("data must be bytes")

    padding_length = block_size - (len(data) % block_size)

    return data + bytes([padding_length]) * padding_length


def _unpad(data, block_size):
    """Remove and validate PKCS#7-style padding."""

    if not data or len(data) % block_size != 0:
        raise ValueError("invalid padded data")

    padding_length = data[-1]

    if padding_length < 1 or padding_length > block_size:
        raise ValueError("invalid padding")

    if data[-padding_length:] != bytes([padding_length]) * padding_length:
        raise ValueError("invalid padding")

    return data[:-padding_length]


# ---------------------------------------------------------------------------
# Example / self-test
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # Standard DES known-answer test:
    #
    # Key:       133457799BBCDFF1
    # Plaintext: 0123456789ABCDEF
    # Cipher:    85E813540F0AB405

    key = bytes.fromhex("133457799BBCDFF1")
    plaintext = bytes.fromhex("0123456789ABCDEF")
    expected = bytes.fromhex("85E813540F0AB405")

    des = DES(key)

    ciphertext = des.encrypt_block(plaintext)
    recovered = des.decrypt_block(ciphertext)

    print("Plaintext :", plaintext.hex().upper())
    print("Ciphertext:", ciphertext.hex().upper())
    print("Expected  :", expected.hex().upper())
    print("Decrypted :", recovered.hex().upper())

    assert ciphertext == expected
    assert recovered == plaintext

    print("DES known-answer test: PASS")

    # CBC example.
    iv = bytes.fromhex("1234567890ABCDEF")
    message = b"Hello, pure Python DES!"

    encrypted = des.encrypt_cbc(message, iv)
    decrypted = des.decrypt_cbc(encrypted, iv)

    print("CBC ciphertext:", encrypted.hex().upper())
    print("CBC plaintext :", decrypted)

    assert decrypted == message

    print("CBC test: PASS")





//output
Plaintext : 0123456789ABCDEF
Ciphertext: 85E813540F0AB405
Expected  : 85E813540F0AB405
Decrypted : 0123456789ABCDEF
DES known-answer test: PASS
CBC ciphertext: 12D37C1F5D05BDC8CAF3D3E19202A0ED2584752E970E5E82
CBC plaintext : b'Hello, pure Python DES!'
CBC test: PASS
