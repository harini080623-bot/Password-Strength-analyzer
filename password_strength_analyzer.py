import re

def analyze_password(password):
    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add at least one uppercase letter.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add at least one lowercase letter.")

    # Check numbers
    if re.search(r"\d", password):
        score += 1
    else:
        suggestions.append("Add at least one number.")

    # Check special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        suggestions.append("Add at least one special character.")

    # Display strength
    if score <= 2:
        strength = "Weak"
    elif score == 3 or score == 4:
        strength = "Medium"
    else:
        strength = "Strong"

    print("\n========== PASSWORD ANALYSIS ==========")
    print(f"Password Strength : {strength}")
    print(f"Score             : {score}/5")

    if suggestions:
        print("\nSuggestions:")
        for suggestion in suggestions:
            print("- " + suggestion)
    else:
        print("\nExcellent! Your password is secure.")

# Main Program
print("======================================")
print("     PASSWORD STRENGTH ANALYZER")
print("======================================")

password = input("Enter your password: ")

analyze_password(password)
