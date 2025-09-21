import tkinter as tk
from tkinter import filedialog, messagebox
from cryptography.fernet import Fernet

# Generate a key (normally you'd save this securely)
key = Fernet.generate_key()
cipher = Fernet(key)

def browse_input_file():
    file_path = filedialog.askopenfilename(
        title="Select Input File",
        filetypes=(("Text Files", "*.txt"), ("All Files", "*.*"))
    )
    if file_path:
        input_entry.delete(0, tk.END)
        input_entry.insert(0, file_path)

def browse_output_file():
    file_path = filedialog.asksaveasfilename(
        title="Save Output File",
        defaultextension=".txt",
        filetypes=(("Text Files", "*.txt"), ("All Files", "*.*"))
    )
    if file_path:
        output_entry.delete(0, tk.END)
        output_entry.insert(0, file_path)

def encrypt_file():
    input_file = input_entry.get()
    output_file = output_entry.get()

    if not input_file or not output_file:
        messagebox.showerror("Error", "Please select both input and output files.")
        return

    try:
        with open(input_file, "rb") as f:
            data = f.read()

        encrypted = cipher.encrypt(data)

        with open(output_file, "wb") as f:
            f.write(encrypted)

        messagebox.showinfo("Success", f"File encrypted successfully!\nSaved as {output_file}")

    except Exception as e:
        messagebox.showerror("Error", f"Encryption failed: {e}")

def decrypt_file():
    input_file = input_entry.get()
    output_file = output_entry.get()

    if not input_file or not output_file:
        messagebox.showerror("Error", "Please select both input and output files.")
        return

    try:
        with open(input_file, "rb") as f:
            encrypted_data = f.read()

        decrypted = cipher.decrypt(encrypted_data)

        with open(output_file, "wb") as f:
            f.write(decrypted)

        messagebox.showinfo("Success", f"File decrypted successfully!\nSaved as {output_file}")

    except Exception as e:
        messagebox.showerror("Error", f"Decryption failed: {e}")

# GUI Setup
app = tk.Tk()
app.title("Zippy - File Encryptor/Decryptor")
app.geometry("600x300")
app.configure(bg="whitesmoke")

# Input file
tk.Label(app, text="Input File:", bg="whitesmoke").grid(row=0, column=0, padx=10, pady=10, sticky="w")
input_entry = tk.Entry(app, width=50)
input_entry.grid(row=0, column=1, padx=10, pady=10)
tk.Button(app, text="Browse", command=browse_input_file).grid(row=0, column=2, padx=10, pady=10)

# Output file
tk.Label(app, text="Output File:", bg="whitesmoke").grid(row=1, column=0, padx=10, pady=10, sticky="w")
output_entry = tk.Entry(app, width=50)
output_entry.grid(row=1, column=1, padx=10, pady=10)
tk.Button(app, text="Save As", command=browse_output_file).grid(row=1, column=2, padx=10, pady=10)

# Buttons
tk.Button(app, text="Encrypt", bg="lightblue", command=encrypt_file).grid(row=2, column=1, pady=20, sticky="e")
tk.Button(app, text="Decrypt", bg="lightgreen", command=decrypt_file).grid(row=2, column=2, pady=20, sticky="w")

app.mainloop()
