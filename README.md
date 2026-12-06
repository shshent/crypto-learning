# 🔐 crypto-learning

> Learn how AES encryption works in Python - and why weak passwords like `greencity123` can be cracked in <1000 tries.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![For](https://img.shields.io/badge/For-Beginners-orange)

### 📂 Files
| File | Kya Karta Hai |
| :--- | :--- |
| `encrypt.py` | Weak password se AES-CBC me encrypt karta hai |
| `secure_app.py` | Strong random key + proper IV se secure version |
| `hack.py` | Weak password ko brute-force karke todta hai - Demo ke liye |

### ⚠️ Main Lesson
**Weak Password = No Encryption**
`greencity123` jaise password ko computer 1 second me try karke tod deta hai. Isliye hamesha **Strong Random Key + PBKDF2 + Random IV** use karo.

### 🚀 How to Run
```bash
pip install cryptography
python encrypt.py
python secure_app.py
python hack.py
