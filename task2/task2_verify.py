from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding


def load_public_key(path: str = "task2_public_key.pem"):
    with open(path, "rb") as f:
        data = f.read()
    return serialization.load_pem_public_key(data)


def verify_signature():
    public_key = load_public_key("task2_public_key.pem")

    with open("task2_message.txt", "rb") as f:
        message = f.read()

    with open("task2_signature.bin", "rb") as f:
        signature = f.read()

    try:
        public_key.verify(
            signature,
            message,
            padding.PKCS1v15(),
            hashes.SHA256(),
        )
        print("Signature is VALID for task2_message.txt")
    except Exception as e:
        print("Signature verification FAILED")
        print(f"Error: {e}")


if __name__ == "__main__":
    verify_signature()
