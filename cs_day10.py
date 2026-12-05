import hashlib
import secrets

# 1. Password ko safe Hash mein badalne ka function
def hash_password(plain_password: str) -> str:
    return hashlib.sha256(plain_password.encode()).hexdigest()

# Maan lo user ne signup kiya (Database mein sirf Hash save hoga)
saved_username = "pawan_admin"
saved_password_hash = hash_password("Alwar@2026")

print("Database mein save hua Hash:", saved_password_hash)
print("-" * 50)

# 2. Login Function (Galat aur Sahi password check karna)
def login(username: str, password: str):
    if username == saved_username and hash_password(password) == saved_password_hash:
        # Login sahi hone par ek unique VIP Session Token generate karna
        token = secrets.token_hex(16)
        print(f"✅ [LOGIN SUCCESS] Welcome {username}!")
        print(f"🔑 Aapka VIP API Token: {token}")
        return token
    else:
        print("❌ [ACCESS DENIED] Galat username ya password!")
        return None

# Test 1: Galat password se koshish
login("pawan_admin", "wrong123")

# Test 2: Sahi password se login
login("pawan_admin", "Alwar@2026")