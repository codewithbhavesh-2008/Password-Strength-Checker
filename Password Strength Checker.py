import getpass
import re
import string

password = getpass.getpass("Enter the password: ").strip()

upper_case = any([1 if c in string.ascii_uppercase else 0 for c in password])
lower_case = any([1 if c in string.ascii_lowercase else 0 for c in password])
special = any([1 if c in string.punctuation else 0 for c in password])
digits = any([1 if c in string.digits else 0 for c in password])

characters = [upper_case, lower_case, special, digits]
length = len(password)
score = 0
advice = []

common = ["123", "123456", "12345678", "password", "password123", "qwerty", "abc123", "hello world", "admin", "letmein"]
is_common = password.lower() in common
has_repeats = re.search(r"(.)\1{2,}", password) is not None

if is_common:
    advice.append("Avoid common passwords (e.g., password, 123456, qwerty).")
else:
    score += 1

if length >= 12:
    score += 2
elif length >= 8:
    score += 1
    advice.append("Make the password at least 12 characters long.")
else:
    advice.append("Make the password at least 12 characters long.")

if upper_case:
    score += 1
else:
    advice.append("Add at least one uppercase letter (A-Z).")

if lower_case:
    score += 1
else:
    advice.append("Add at least one lowercase letter (a-z).")

if digits:
    score += 1
else:
    advice.append("Add at least one digit (0-9).")

if special:
    score += 1
else:
    advice.append("Add at least one special character (e.g., !, @, #, $, %).")

if has_repeats:
    advice.append("Avoid repeating the same character 3 or more times in a row.")
else:
    score += 1

print(f"Password length: {length}")
print(f"Character types used: {sum(characters)} / 4")

if is_common or score < 5:
    rating = "Weak"
elif score < 7:
    rating = "Medium"
else:
    rating = "Strong"

print(f"Rating: {rating} (Score: {score} / 8)")

if advice:
    print("How to make it stronger:")
    for tip in advice:
        print(f"- {tip}")
else:
    print("Your password meets all strength requirements!")
