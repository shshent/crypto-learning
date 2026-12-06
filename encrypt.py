# pip install pycryptodome - ye ho chuka hai tumhara

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
import hashlib

# 1. Password se key banao
password = "greencity123"
key = hashlib.sha256(password.encode()).digest()

# 2. Message encrypt karo
message = "Player Score: 9999"
cipher = AES.new(key, AES.MODE_CBC)
encrypted = cipher.encrypt(pad(message.encode(), AES.block_size))

print(f"Encrypted: {encrypted.hex()}")
print(f"IV: {cipher.iv.hex()}")

# 3. Decrypt karo
cipher2 = AES.new(key, AES.MODE_CBC, iv=cipher.iv)
decrypted = unpad(cipher2.decrypt(encrypted), AES.block_size)
print(f"Decrypted: {decrypted.decode()}")

### 2. Code me Ye 3 Improvement Karo

**a) `encrypt.py` me:**
Abhi tum direct password use kar rahe ho. Usme ye add karo - Yehi asli seekhne wali cheez hai:
- `PBKDF2` se key banao
- `Salt` ko alag se save karo

**b) `secure_app.py` me:**
- Har baar `os.urandom(16)` se naya IV banao
- IV ko encrypted message ke saath chipka ke bhejo

**c) `hack.py` me:**
- Time bhi dikhao - `Kitne tries me / Kitne second me crack hua` - Ye dekh ke logon ko samajh aayega

### 3. Repo Structure Improve Karo

Abhi sirf 3 file hai. Ye 3 file aur add karo, repo ekdum professional lagega:

1.  `requirements.txt` - Usme likho: `cryptography`
2.  `.gitignore` - Usme likho: `__pycache__/`
3.  `LICENSE` - GitHub se MIT License add karo

### Sabse Bada Improvement:

Ek **Demo Video / Screenshot** add karo README me - Jaise `hack.py` chala ke password crack hote hue dikhao. Logon ko wahi sabse zyada samajh aayega.

Batao, kya karu?
**1. `encrypt.py` + `secure_app.py` ka pura improved code bana du?**
**2. Ya pehle README hi update kar de?**

Tum `encrypt.py` ka screenshot bhej de, mai usi ko fix karke improved version de dunga.
