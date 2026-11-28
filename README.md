# Python Integrity Lab

A small Python 3 command-line lab for checking message and file integrity. It uses only the standard library.

## Run the lab

1. Create a sample text file, such as `data.txt`, with a line of fictional data.
2. Run `python lab5_integrity.py`. Enter a message when prompted.
3. The script prints its SHA-256 digest, checks an HMAC before and after a one-character edit, and shows how a repeated request is rejected.
4. Enter the path to your sample file. When prompted, edit and save it, then press Enter to compare its new digest with the saved baseline.

The script keeps the first file digest in a sibling `.sha256` file. The baseline must be trusted for the comparison to be meaningful. The HMAC key and used nonces live in memory for one run.
