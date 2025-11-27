# Task 2 – Digital Signatures


# Task 2 – Digital Signatures (Applied Cryptography)

This task demonstrates how to create and verify a digital signature using RSA.

---

## 1. Key Generation and Signing

The script `task2_sign.py` performs the following steps:

1. Generates an RSA key pair if it does not exist:
   - `task2_private_key.pem`
   - `task2_public_key.pem`
2. Reads the message from:
   - `task2_message.txt`
3. Creates a digital signature over the message using:
   - RSA with PKCS#1 v1.5 padding
   - SHA-256 hash function
4. Saves the signature to:
   - `task2_signature.bin`

Run:

```bash
python3 task2_sign.py

2. Signature Verification

The script task2_verify.py verifies the signature:

Loads the RSA public key from:

task2_public_key.pem

Reads:

task2_message.txt

task2_signature.bin

Verifies the signature using:

RSA, PKCS#1 v1.5, SHA-256

If the signature is valid, it prints:


Signature is VALID for task2_message.txt

Run:

python3 task2_verify.py


3. Output Files

Task 2 produces:

task2_message.txt

task2_signature.bin

task2_private_key.pem

task2_public_key.pem

task2_sign.py

task2_verify.py

README_task2.md

4. Summary

This task shows how digital signatures provide:

Integrity: the message cannot be modified without breaking the signature

Authentication: only the holder of the private key can create a valid signature

Non-repudiation: the signer cannot easily deny having signed the message