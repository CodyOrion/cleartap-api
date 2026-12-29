from app.security import hash_password, verify_password

# Tests for hashing passwords and verifying said hashes
def test_hash_password():
    password = "ExamplePassword123"
    hashed = hash_password(password)

    assert hashed != password
    assert isinstance(hashed, str)

def test_verify_correct_password():
    password = "ExamplePassword123"
    hashed = hash_password(password)

    assert verify_password(password, hashed) == True

def test_verify_incorrect_password():
    password = "ExamplePassword123"
    hashed = hash_password("ExamplePassword321")

    assert verify_password(password, hashed) == False

def test_password_salting():
    password = "ExamplePassword123"
    first_hashed = hash_password(password)
    second_hashed = hash_password(password)

    assert first_hashed != second_hashed
    assert verify_password(password, first_hashed) == True
    assert verify_password(password, second_hashed) == True