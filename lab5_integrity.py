"""Run with Python 3: python lab5_integrity.py"""

import hashlib
import hmac
import json
import secrets
from pathlib import Path


def tag(key, message):
    return hmac.new(key, message.encode("utf-8"), hashlib.sha256).hexdigest()


def request_body(message, nonce):
    return json.dumps([message, nonce], ensure_ascii=False)


def accept_request(key, seen, message, nonce, signature):
    if not hmac.compare_digest(tag(key, request_body(message, nonce)), signature):
        return "REJECTED (invalid MAC)"
    if nonce in seen:
        return "REJECTED (duplicate nonce)"
    seen.add(nonce)
    return "ACCEPTED"


def file_hash(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    message = input("Enter a string: ")
    print("Original input:", message)
    print("SHA-256:", hashlib.sha256(message.encode("utf-8")).hexdigest())

    key = secrets.token_bytes(32)
    signature = tag(key, message)
    print("\nHMAC-SHA-256:", signature)
    for candidate in (message, message + "!"):
        valid = hmac.compare_digest(signature, tag(key, candidate))
        print(f"{candidate!r} -> MAC verified: {valid}")

    seen = set()
    for request_number in (1, 2):
        nonce = secrets.token_hex(16)
        signature = tag(key, request_body(message, nonce))
        print(f"\nRequest {request_number}, nonce: {nonce}")
        print("First delivery:", accept_request(key, seen, message, nonce, signature))
        if request_number == 1:
            print("Same request again:", accept_request(key, seen, message, nonce, signature))

    path = Path(input("\nFile to check: "))
    baseline = path.with_name(path.name + ".sha256")
    original = file_hash(path)
    # Preserve an existing baseline across runs.
    try:
        with baseline.open("x", encoding="ascii") as stream:
            stream.write(original + "\n")
    except FileExistsError:
        print("Using existing baseline:", baseline)
    original = baseline.read_text(encoding="ascii").strip()
    print("Stored baseline:", baseline)
    print("Original SHA-256:", original)
    input("Edit and save the file, then press Enter: ")
    current = file_hash(path)
    print("Current SHA-256: ", current)
    print("File unchanged." if current == original else "ALERT: File has been tampered!")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError) as error:
        raise SystemExit(f"File check failed: {error}")
