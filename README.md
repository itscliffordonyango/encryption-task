# Zippy - File Encryptor/Decryptor

Zippy is a simple desktop application built with **Python** and **Tkinter** that allows users to encrypt and decrypt text files using the **Fernet symmetric encryption algorithm** from the `cryptography` library.

---

## 🚀 Features
- Browse and select an **input file** for encryption or decryption.  
- Choose or create an **output file** to save the results.  
- **Encrypt** text files into a secure, unreadable format.  
- **Decrypt** previously encrypted files back to their original form.  
- User-friendly graphical interface built with Tkinter.  

---

## 📦 Requirements
Make sure you have the following installed:

- Python 3.3+  
- Required libraries:
  ```bash
  pip install cryptography
  ```

---

## 🖥️ Usage

Run the app:

```bash
python main.py
```

1. Click **Browse** to select an input file.  
2. Click **Save As** to specify or create an output file.  
3. Choose **Encrypt** or **Decrypt** depending on the operation.  
4. The result will be saved in the output file you selected.  

---

## 🔑 About Encryption

This project uses **Fernet encryption**, which is part of the `cryptography` library.

- Fernet guarantees that data encrypted cannot be manipulated or read without the key.  
- For simplicity, this demo generates a new key each time the app runs.  

⚠️ **Note:** Because a new key is generated on each run, files encrypted in one session can only be decrypted in the same session.  
If you want persistent encryption/decryption, you will need to add **key saving and loading functionality**.

---

## 📂 Project Structure
```
Zippy/
│── main.py        # The main application script
│── frontend.py    # The Tkinter-based GUI
│── README.md      # Documentation
```

---

## 📝 Future Improvements
- Add **key saving/loading** so encrypted files can be shared and decrypted later.  
- Support multiple encryption algorithms (e.g., Caesar cipher, AES).  
- Add drag-and-drop support for easier file selection.  
- Package into a standalone executable with PyInstaller.  

---

## 📜 License
This project is for educational purposes. Feel free to use and modify it.
