🔐 Pure Python DES

A from-scratch implementation of the Data Encryption Standard (DES) using pure Python — no third-party cryptographic libraries.

📌 About

This project implements the classic DES encryption algorithm from scratch to understand how block ciphers work internally.

The implementation includes the main components of DES, including:

🔑 DES key generation and scheduling
🔄 Initial and final permutations
🧩 Feistel structure
📦 Expansion and permutation functions
🔢 DES S-Boxes
🔐 Encryption and decryption
🔗 ECB and CBC modes
🧱 Padding and unpadding
🛠️ Technologies
Language: Python 3
Libraries: Python standard library only
External cryptographic libraries: None
▶️ How to Run

Clone the repository:

git clone <your-repository-url>
cd pure-python-des


Run the program:

python des.py

🧪 Testing

The program includes a standard DES test vector to verify that the encryption and decryption implementation works correctly.

It also includes a CBC mode test.

📂 Project Structure
pure-python-des/
│
├── des.py       # DES implementation
└── README.md    # Project documentation

⚠️ Security Note

DES is a historically important encryption algorithm, but its 56-bit effective key size is no longer considered secure against modern attacks.

This project is intended for educational purposes and understanding the internal working of DES, not for protecting sensitive information.

🎯 Learning Objective

The main goal of this project is to understand how DES works internally by implementing its operations without relying on ready-made cryptographic libraries.

Built with 🐍 Python
