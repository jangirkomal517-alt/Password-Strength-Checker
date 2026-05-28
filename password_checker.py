# Password Strength Checker

import re

def check_password(password):
    strength = 0

    # Length check
    if len(password) >= 8:
        strength += 1

    # Uppercase check
    if re.search("[A-Z]", password):
        strength += 1

    # Lowercase check
    if re.search("[a-z]", password):
        strength += 1

    # Digit check
    if re.search("[0-9]", password):
        strength += 1

    # Special character check
    if re.search("[@#$%^&*]", password):
        strength += 1

    # Result
    if strength <= 2:
        print("❌ Weak Password")
    elif strength == 3 or strength == 4:
        print("⚠️ Medium Password")
    else:
        print("✅ Strong Password")

# Main program
password = input("Enter your password: ")
check_password(password)