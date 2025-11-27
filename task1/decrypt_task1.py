from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def load_private_key(path: str = "private_key.pem"):
    with open(path, "rb") as f:
        data = f.read()
    return serialization.load_pem_private_key(data, password=None)


def decrypt_message():
    private_key = load_private_key("private_key.pem")

    with open("aes_key_encrypted.bin", "rb") as f:
        encrypted_aes_key = f.read()

    aes_key = private_key.decrypt(
        encrypted_aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    with open("encrypted_message.bin", "rb") as f:
        data = f.read()

    nonce = data[:12]
    ciphertext = data[12:]

    aesgcm = AESGCM(aes_key)

    plaintext = aesgcm.decrypt(nonce, ciphertext, None)

    with open("decrypted_message.txt", "wb") as f:
        f.write(plaintext)

    print("Decrypted message written to decrypted_message.txt")


if __name__ == "__main__":
    decrypt_message()
