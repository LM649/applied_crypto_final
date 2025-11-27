import hashlib


def load_hash(path: str = "hashed.txt") -> str:
    with open(path, "r") as f:
        return f.read().strip()


def crack_password(hash_hex: str, wordlist_path: str = "wordlist.txt"):
    with open(wordlist_path, "r") as f:
        for line in f:
            candidate = line.strip()
            if not candidate:
                continue

            candidate_hash = hashlib.sha256(candidate.encode("utf-8")).hexdigest()
            if candidate_hash == hash_hex:
                return candidate

    return None


if __name__ == "__main__":
    target_hash = load_hash("hashed.txt")
    result = crack_password(target_hash, "wordlist.txt")

    if result is not None:
        print(f"[+] Password found: {result}")
    else:
        print("[-] Password not found in wordlist.")
