
from modules.authentication import register_user

print("===== USER REGISTRATION TEST =====")

name = input("Enter your full name: ")
email = input("Enter your email: ")
password = input("Enter your password: ")

success, message = register_user(
    name,
    email,
    password
)

print("\nResult:", message)
