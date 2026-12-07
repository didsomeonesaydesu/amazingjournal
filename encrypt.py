from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError


def hash_password(plain_password: str):
    return PasswordHasher().hash(plain_password)


def check_password(plain_password: str, stored_hash: str):
    try:
        return PasswordHasher().verify(stored_hash, plain_password)
    except VerifyMismatchError:
        return False


saved_hash = "$argon2id$v=19$m=65536,t=3,p=4$Gk18ZAu8GBZ53y6OtZ7gHQ$nNonDy7G1ptKm7sQybKi0OSB5MCwiqWldkdVyR8dU9Q"


