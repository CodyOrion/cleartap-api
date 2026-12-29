from pwdlib import PasswordHash

password_hasher = PasswordHash.recommended()

# Function to hash a password using pwdlib
def hash_password(password: str) -> str:
    return password_hasher.hash(password)


# Function to verify a password using pwdlib
def verify_password(password: str, hashed_password: str) -> bool:
    return password_hasher.verify(password, hashed_password)
