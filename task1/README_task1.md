# Task 1 – Encrypted Messaging


# Task 1 – Encrypted Messaging System (Applied Cryptography)

This task implements a secure message exchange between User A and User B using a hybrid cryptosystem that combines RSA and AES.

---

## 1. Key Generation (User A)

User A generates an RSA key pair:

- `private_key.pem`
- `public_key.pem`

RSA parameters:
- Key size: 2048 bits
- Public exponent: 65537
- Encoding: PEM
- Padding: OAEP with SHA-256 (when decrypting AES key)

Files created by running:


python3 main_task1.py




---

## 2. Message Encryption (User B)

User B performs the following:

1. Reads `message.txt`
2. Generates a random AES-256 key
3. Encrypts the message using AES-GCM
4. Saves encrypted output to:
   - `encrypted_message.bin` (nonce + ciphertext)
5. Encrypts the AES key with User A's RSA public key
6. Saves encrypted AES key to:
   - `aes_key_encrypted.bin`

Encryption is done using:


python3 main_task1.py


---

## 3. Message Decryption (User A)

User A decrypts as follows:

1. Loads `private_key.pem`
2. Decrypts AES key from `aes_key_encrypted.bin` using RSA-OAEP
3. Reads `encrypted_message.bin` (nonce + ciphertext)
4. Decrypts the message using AES-GCM
5. Writes plaintext into:
   - `decrypted_message.txt`

Decryption script:



python3 decrypt_task1.py


---

## 4. Output Files

Task 1 produces these files:

- `message.txt` (input)
- `encrypted_message.bin`
- `aes_key_encrypted.bin`
- `decrypted_message.txt`
- `private_key.pem`
- `public_key.pem`
- `main_task1.py`
- `decrypt_task1.py`

---

## 5. Summary

This task demonstrates a hybrid cryptographic workflow:

- **Asymmetric encryption** (RSA-OAEP) for key exchange  
- **Symmetric encryption** (AES-GCM) for message confidentiality  
- **Message integrity protection** via GCM authentication tag  

The system ensures confidentiality, integrity, and secure key transport between User A and User B.
