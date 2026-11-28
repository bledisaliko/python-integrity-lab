# Python Integrity Lab

What happens if you add a single character to a message? In this lab, `Patient123` passes the HMAC check. Add an exclamation mark and the same check fails. The script also tries sending a valid request twice. It rejects the second copy because it has already seen that request's nonce.

## Try it

Create a file called `data.txt` in the project folder and type `pending` in it. Then run the script with Python 3:

```sh
python lab5_integrity.py
```

Enter `Patient123` at the first prompt to see its SHA-256 hash and the message checks. At the file prompt, enter `data.txt`. When the script pauses, change `pending` to `reviewed`, save the file, and press Enter. You'll see a tampering alert because the new hash differs from the original saved in `data.txt.sha256`.
