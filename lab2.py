import sys
import json
from typing import List, Tuple

def validate(bits: str) -> List[int]:
    if not isinstance(bits, str):
        raise ValueError("Input must be a string.")
    s = bits.strip().replace(" ", "")
    if len(s) != 7:
        raise ValueError(f"Expected 7 characters of '0'/'1'. Got: {bits!r}")
    for c in s:
        if c not in "01":
            raise ValueError(f"Expected 7 characters of '0'/'1'. Got: {bits!r}")
    return [int(c) for c in s]

def syndrome(b: List[int]) -> Tuple[int, int, int]:
    s1 = (b[0] ^ b[2] ^ b[4] ^ b[6]) & 1
    s2 = (b[1] ^ b[2] ^ b[5] ^ b[6]) & 1
    s3 = (b[3] ^ b[4] ^ b[5] ^ b[6]) & 1
    return s1, s2, s3

def decode_hamming74(bits: str):
    b = validate(bits)
    s1, s2, s3 = syndrome(b)
    pos = s1 + (s2 * 2) + (s3 * 4)
    corrected = b.copy()
    if pos != 0:
        corrected[pos - 1] = 1 - corrected[pos - 1]
    info = [corrected[2], corrected[4], corrected[5], corrected[6]]
    result = {
        "input": "".join(map(str, b)),
        "syndrome": (s1, s2, s3),
        "error_position": pos,
        "corrected_codeword": "".join(map(str, corrected)),
        "info_bits": "".join(map(str, info)),
    }
    return result

def main():
    if len(sys.argv) == 2:
        data = sys.argv[1]
    else:
        data = input("Enter 7 bits (e.g., 1010101): ").strip()
    try:
        result = decode_hamming74(data)
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(f"ERROR: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
