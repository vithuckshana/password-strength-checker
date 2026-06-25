password = input("Enter your password: ")

has_uppercase = False
has_lowercase = False
has_number = False
has_special = False

for character in password:

    if character.isupper():
        has_uppercase = True

    if character.islower():
        has_lowercase = True

    if character.isdigit():
        has_number = True

    if not character.isalnum():
        has_special = True

score = 0

if len(password) >= 8:
    score += 1

if has_uppercase:
    score += 1

if has_lowercase:
    score += 1

if has_number:
    score += 1

if has_special:
    score += 1

print("\nPassword Analysis")
print("-----------------")
print("Length:", len(password))
print("Contains Uppercase:", has_uppercase)
print("Contains Lowercase:", has_lowercase)
print("Contains Number:", has_number)
print("Contains Special Character:", has_special)
print("Score:", score, "/ 5")

if score <= 2:
    print("Password Strength: Weak")
elif score <= 4:
    print("Password Strength: Medium")
else:
    print("Password Strength: Strong")