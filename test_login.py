
from modules.authentication import login_user

print("===== USER LOGIN TEST =====")

email = input("Enter your registered email: ")
password = input("Enter your password: ")

success, result = login_user(email, password)

if success:
    print("\nLogin successful!")
    print("Name:", result["full_name"])
    print("Email:", result["email"])
    print("Role:", result["role"])
    print("Permissions:", result["permissions"])

else:
    print("\nLogin failed:", result)