from cryptography.fernet import Fernet
import os

# === Caesar Cipher ===
def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    for char in text:
        if char.isalpha():
            shift_base = 65 if char.isupper() else 97
            if mode == 'encrypt':
                result += chr((ord(char) - shift_base + shift) % 26 + shift_base)
            else:
                result += chr((ord(char) - shift_base - shift) % 26 + shift_base)
        else:
            result += char
    return result

def caesar_encrypt_file(input_file, output_file, shift=3):
    with open(input_file, 'r') as f:
        text = f.read()
    encrypted_text = caesar_cipher(text, shift, 'encrypt')
    with open(output_file, 'w') as f:
        f.write(encrypted_text)

def caesar_decrypt_file(input_file, output_file, shift=3):
    with open(input_file, 'r') as f:
        text = f.read()
    decrypted_text = caesar_cipher(text, shift, 'decrypt')
    with open(output_file, 'w') as f:
        f.write(decrypted_text)


# === Fernet Encryption ===
def generate_key():
    key = Fernet.generate_key()
    with open("secret.key", "wb") as key_file:
        key_file.write(key)

def load_key():
    if not os.path.exists("secret.key"):
        generate_key()
    return open("secret.key", "rb").read()

def fernet_encrypt_file(input_file, output_file):
    key = load_key()
    fernet = Fernet(key)
    with open(input_file, "rb") as file:
        original = file.read()
    encrypted = fernet.encrypt(original)
    with open(output_file, "wb") as encrypted_file:
        encrypted_file.write(encrypted)

def fernet_decrypt_file(input_file, output_file):
    key = load_key()
    fernet = Fernet(key)
    with open(input_file, "rb") as enc_file:
        encrypted = enc_file.read()
    decrypted = fernet.decrypt(encrypted)
    with open(output_file, "wb") as dec_file:
        dec_file.write(decrypted)


# === CLI entry (optional) ===
if __name__ == "__main__":
    choice = input("Do you want to (E)ncrypt or (D)ecrypt a file? ").lower()

    infile = input("Enter input file path: ")
    outfile = input("Enter output file path: ")

    if choice.startswith("e"):
        fernet_encrypt_file(infile, outfile)
        print(f"Encrypted -> {outfile}")
    elif choice.startswith("d"):
        fernet_decrypt_file(infile, outfile)
        print(f"Decrypted -> {outfile}")
    else:
        print("Invalid choice.")
