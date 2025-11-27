import os

from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM


def generate_rsa_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )

    public_key = private_key.public_key()

    with open("private_key.pem", "wb") as f:
        f.write(
            private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.TraditionalOpenSSL,
                encryption_algorithm=serialization.NoEncryption(),
            )
        )

    with open("public_key.pem", "wb") as f:
        f.write(
            public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo,
            )
        )


def load_public_key(path: str = "public_key.pem"):
    with open(path, "rb") as f:
        data = f.read()
    return serialization.load_pem_public_key(data)


def encrypt_message():

    with open("message.txt", "rb") as f:
        plaintext = f.read()


    aes_key = AESGCM.generate_key(bit_length=256)
    aesgcm = AESGCM(aes_key)


    nonce = os.urandom(12)


    ciphertext = aesgcm.encrypt(nonce, plaintext, None)


    with open("encrypted_message.bin", "wb") as f:
        f.write(nonce + ciphertext)


    public_key = load_public_key("public_key.pem")

    encrypted_aes_key = public_key.encrypt(
        aes_key,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )


    with open("aes_key_encrypted.bin", "wb") as f:
        f.write(encrypted_aes_key)

    print("Encrypted message saved to encrypted_message.bin")
    print("RSA-encrypted AES key saved to aes_key_encrypted.bin")


if __name__ == "__main__":


    encrypt_message()
