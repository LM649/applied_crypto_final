from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization


def generate_rsa_keys():
    private_key = rsa.generate_private_key(
        public_exponent=65537,
        key_size=2048,
    )

    public_key = private_key.public_key()

    with open("task2_private_key.pem", "wb") as f:
        f.write(
            private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.TraditionalOpenSSL,
                encryption_algorithm=serialization.NoEncryption(),
            )
        )

    with open("task2_public_key.pem", "wb") as f:
        f.write(
            public_key.public_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PublicFormat.SubjectPublicKeyInfo,
            )
        )

    return private_key, public_key


def load_private_key(path: str = "task2_private_key.pem"):
    with open(path, "rb") as f:
        data = f.read()
    return serialization.load_pem_private_key(data, password=None)


def sign_message():
    try:
        private_key = load_private_key()
    except FileNotFoundError:
        private_key, _ = generate_rsa_keys()

    with open("task2_message.txt", "rb") as f:
        message = f.read()

    signature = private_key.sign(
        message,
        padding.PKCS1v15(),
        hashes.SHA256(),
    )

    with open("task2_signature.bin", "wb") as f:
        f.write(signature)

    print("Signature written to task2_signature.bin")
    print("Keys stored in task2_private_key.pem and task2_public_key.pem")


if __name__ == "__main__":
    sign_message()
