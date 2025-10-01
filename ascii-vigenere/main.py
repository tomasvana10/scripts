import argparse
import getpass
import string
import hashlib
from typing import Literal
from dataclasses import dataclass

base_charset = string.ascii_lowercase + string.ascii_uppercase + string.digits

@dataclass
class Args:
    action: Literal["encrypt"] | Literal["decrypt"]
    count: int
    words: str


def vigenere(charset: str, words: list[str], passphrase: str, encrypt: bool = True):
    charset_len = len(charset)
    hash_bytes = hashlib.sha256(passphrase.encode()).digest()
    shifts = [b % charset_len for b in hash_bytes]

    result: list[str] = []
    pos = 0

    for word in words:
        rword = ""
        for c in word:
            if c in charset:
                idx = charset.index(c)
                s = shifts[pos % len(shifts)]
                if not encrypt:
                    s = -s
                rword += charset[(idx + s) % charset_len]
            else:
                rword += c
            pos += 1
        result.append(rword)

    return result


def get_words(args: Args):
    if args.action in ("encrypt", "decrypt"):
        return args.words.split(",")
    return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="encrypt or decrypt a comma separated list of words with a passphrase"
    )
    parser.add_argument("action", help="(encrypt | decrypt)")
    parser.add_argument(
        "count", type=int, help="amount of expected words for validation"
    )
    parser.add_argument("words", help="words in csv format")

    data = parser.parse_args()
    args = Args(
        action=data.action,
        count=data.count,
        words=data.words,
    )
    words = get_words(args)
    if not words:
        raise ValueError("action must be 'encrypt' or 'decrypt'")
    if len(words) != args.count:
        raise ValueError("count != len(words))")

    passphrase = getpass.getpass("passphrase: ")
    result = vigenere(base_charset, words, passphrase, args.action == "encrypt")

    print("output:", ",".join(result))
