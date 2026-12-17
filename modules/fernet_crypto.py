from cryptography.fernet import Fernet, InvalidToken
def generate_key(key_file):
    if not key_file:
        print("Key filename cannot be empty")
        return
    key = Fernet.generate_key()
    try:
        with open(key_file, "wb") as f:
            f.write(key)
        print(f"Key saved to {key_file}")
    except OSError as err:
        print("key not saved:", err)

def load_key(key_file):
    try:
        with open(key_file, "rb") as f:
            return f.read().strip()
    except FileNotFoundError:
        print("Key file not found.")
        return None
    except OSError as err:
        print("Could not read key:", err)  
        return None

def encrypt_file(key_file, input_file, output_file):
    key = load_key(key_file)
    if key is None:
        return
    try:
        fernet = Fernet(key)
    except ValueError:
        print("Invalid key file.")
        return
    try:
        with open(input_file, "rb") as f:
            data = f.read()
    except OSError as err:
        print("Invalid File.", err)
        return
    encrypted = fernet.encrypt(data)
    try:
        with open(output_file, "wb") as f:
            f.write(encrypted)
            print("File has been encrypted.")
    except OSError as err:
        print("Could not encrypt file.", err)

def decrypt_file(key_file, input_file, output_file):
    key = load_key(key_file)
    if key is None:
        return
    try:
        fernet = Fernet(key)
    except ValueError:
        print("Invalid key file.")
        return
    try:
        with open(input_file, "rb") as f:
            data = f.read()
    except OSError as err:
        print("Invalid File.", err)
        return
    try:
        decrypted = fernet.decrypt(data)
    except InvalidToken:
        print("Decryption failed: Wrong key or corrupted file.")
        return
    try:
        with open(output_file, "wb") as f:
            f.write(decrypted)
            print("File has been decrypted.")
    except OSError as err:
        print("Could not decrypt file.", err)

def run_crypto():
    print("1. Generate Key")
    print("2. Encrypt File")
    print("3. Decrypt File")
    choice = input("Choose an option: ").strip()
    if choice == "1":
        key_file = input("Enter key file name: ").strip()
        generate_key(key_file)
    elif choice == "2":
        key_file = input("Enter key filename: ").strip()
        input_file = input("Enter file to encrypt: ").strip()
        output_file = input("Enter file output filename: ").strip()
        encrypt_file(key_file, input_file, output_file)
    elif choice == "3":
        key_file = input("Enter key filename: ").strip()
        input_file = input("Enter file to decrypt: ").strip()
        output_file = input("Enter file output filename: ").strip()
        decrypt_file(key_file, input_file, output_file)
    else:
        print("Invalid Option")
        return
if __name__ == "__main__":
    run_crypto()