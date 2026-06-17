import getpass
import string

def check_password_strength(password):
    length = len(password)

    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(char in string.punctuation for char in password)

    score = 0

    if length >= 8:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_symbol:
        score += 1

    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    print("\n----- Password Analysis -----")
    print("Password Length :", length)
    print("Uppercase Found :", "Yes" if has_upper else "No")
    print("Lowercase Found :", "Yes" if has_lower else "No")
    print("Number Found    :", "Yes" if has_digit else "No")
    print("Symbol Found    :", "Yes" if has_symbol else "No")
    print("Password Strength :", strength)

    print("\nSuggestions:")
    if length < 8:
        print("- Use at least 8 characters")
    if not has_upper:
        print("- Add uppercase letters")
    if not has_lower:
        print("- Add lowercase letters")
    if not has_digit:
        print("- Add numbers")
    if not has_symbol:
        print("- Add special characters")

def show_rules():
    print("\n----- Password Rules -----")
    print("1. Use at least 8 characters")
    print("2. Include uppercase letters (A-Z)")
    print("3. Include lowercase letters (a-z)")
    print("4. Include numbers (0-9)")
    print("5. Include special symbols (@, #, $, %, etc.)")

def main():
    while True:
        print("\n===== PASSWORD STRENGTH CHECKER =====")
        print("1. Check Password Strength")
        print("2. View Password Rules")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            password = getpass.getpass("Enter Password: ")

            if password.strip() == "":
                print("Password cannot be empty!")
            else:
                check_password_strength(password)

        elif choice == "2":
            show_rules()

        elif choice == "3":
            print("Thank you for using Password Strength Checker!")
            break

        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    main()