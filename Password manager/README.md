
# 🔐 Password Manager

## About

Password Manager is a Python-based application designed to securely store and manage passwords.

It uses the Python `cryptography` library to encrypt sensitive information, helping protect stored passwords from being directly readable.

The project demonstrates the implementation of encryption and basic password management functionality using Python.

## Features

- Store website or application credentials.
- Encrypt passwords using the `cryptography` library.
- Decrypt stored passwords when needed.
- Securely manage saved credentials.
- Simple and easy-to-use interface.

## Technologies Used

- Python 3
- Cryptography library
- File handling
- Encryption and decryption

## Installation

**1. Navigate to the project directory**

```bash
cd Password-Manager
```

**2. Install the required library**

```bash
pip install cryptography
```

**3. Run the application**

```bash
python main.py
```

## Project Structure

```text
Password-Manager/
│
├── main.py
├── README.md
└── [other project files]
```

## How It Works

1. The user enters the credentials they want to save.
2. The application encrypts sensitive password data using the `cryptography` library.
3. The encrypted data is stored for future use.
4. When the user needs a password, the application decrypts the stored data.

## Security Notes

- Passwords are encrypted before storage.
- Encryption keys must be protected and should not be uploaded to GitHub.
- Never commit secret keys, master passwords, or sensitive credential files.
- Keep backups of important encryption keys in a secure location.

**Note:** Encryption helps protect stored credentials, but the overall security of the application also depends on key management and how credentials are handled.

## Learning Outcomes

- Understanding encryption and decryption.
- Working with Python's `cryptography` library.
- Handling sensitive information.
- File handling in Python.
- Understanding basic application security.
- Building a practical Python project.

## Future Improvements

- Add a master password system.
- Implement password generation.
- Add a search functionality for saved credentials.
- Add stronger authentication and key management.

## Author

Aditya Mishra
