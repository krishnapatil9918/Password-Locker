# 🔐 CLI Password Locker

Store passwords securely with encoding (Base64 / Caesar Cipher) and protect them using a master password.

---

## 📌 About This Project

This is a beginner–friendly **command-line based Password Locker** developed in Python.

It allows users to:

- ✅ Store passwords with service names
- ✅ Encode passwords using **Base64** or **Caesar Cipher**
- ✅ Protect access using a **master password**
- ✅ Save encoded passwords to a `.txt` file

---

## 🚀 Features

| Feature | Description |
|--------|-------------|
| 🔑 Master Password | Blocks unauthorized access |
| ➕ Add Password | Store a password with a custom service name |
| 🔒 Encoding Options | Base64 or Caesar Cipher encoding |
| 📄 Persistent Storage | Saves data to a `.txt` file |
| 👀 View Stored Passwords | Displays stored encoded passwords |

---

## 🛠️ Technologies Used

- **Python 3**
- Standard library module: `base64`
- Concepts used:
  - File handling
  - Functions
  - Loops
  - Basic string manipulation

---

## 🧠 How It Works

1. When the program starts, the user must enter the **master password** (default: `1234`).
2. The user selects an option from the menu:
   - Add a new password
   - View saved passwords
   - Exit the program
3. The user enters:
   - Service name
   - Password
   - Choice of encoding (Base64 / Caesar Cipher)
4. The data is stored in a `.txt` file in this format:
    -- Service name : Instagram
    -- Encoding : base64
    -- Password : aW5zdGFncmFtX3Bhc3N3b3JkCg==


---

## 📂 Project Structure

    password_locker/
    │
    ├── password_locker.py # Main script
    ├── service&passcode.txt # Stored encoded passwords
    └── README.md # Documentation


---

## ▶️ Run the Program

Open the terminal / command prompt and run:

```bash
python password_locker.py
```

---

### 🛡️ Security Note

This project is for learning purposes.
Base64 and Caesar Cipher are not secure encryption methods for storing real passwords.

---

### ✨ Future Enhancements

    - Mask password input using getpass

    - Store data in JSON / SQLite

    - Replace encoding with AES encryption for real security

    - Add GUI using Tkinter or PyQt

---

### 🤝 Contributing

Feel free to fork, improve, and contribute to the project!

---

### 📄 License

This project is open-source and free to use.

---

```yaml
✅ Let me know if you want me to generate a **GUI version (Tkinter)** or add stronger security (AES encryption).
```
