"""
Project 2 - Password Generator Tool
SoftGrowTech Internship Task 2
Generates secure random passwords with user-defined options.
"""

import random
import string


def generate_password(length, use_letters=True, use_numbers=True, use_special=True):
    """Generate a secure random password based on given parameters."""

    character_pool = ""

    if use_letters:
        character_pool += string.ascii_letters       # a-z, A-Z
    if use_numbers:
        character_pool += string.digits              # 0-9
    if use_special:
        character_pool += string.punctuation         # !@#$%^&*...

    if not character_pool:
        return None

    # Guarantee at least one character from each selected category
    guaranteed = []
    if use_letters:
        guaranteed.append(random.choice(string.ascii_uppercase))
        guaranteed.append(random.choice(string.ascii_lowercase))
    if use_numbers:
        guaranteed.append(random.choice(string.digits))
    if use_special:
        guaranteed.append(random.choice(string.punctuation))

    # Fill the rest randomly
    remaining_length = length - len(guaranteed)
    if remaining_length < 0:
        remaining_length = 0

    rest = [random.choice(character_pool) for _ in range(remaining_length)]

    password_list = guaranteed + rest
    random.shuffle(password_list)

    return "".join(password_list)


def get_yes_no(prompt):
    """Helper to get a yes/no answer from the user."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        elif answer in ("n", "no"):
            return False
        else:
            print("  ⚠️  Please enter 'y' or 'n'.")


def get_positive_int(prompt, min_val=4, max_val=128):
    """Helper to get a valid integer within a range."""
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            else:
                print(f"  ⚠️  Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  ⚠️  Invalid input. Please enter a whole number.")


def password_strength(password):
    """Return a simple strength label based on length and character variety."""
    has_upper  = any(c.isupper() for c in password)
    has_lower  = any(c.islower() for c in password)
    has_digit  = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    variety    = sum([has_upper, has_lower, has_digit, has_symbol])
    length     = len(password)

    if length >= 16 and variety == 4:
        return "🔒 Very Strong"
    elif length >= 12 and variety >= 3:
        return "🟢 Strong"
    elif length >= 8 and variety >= 2:
        return "🟡 Moderate"
    else:
        return "🔴 Weak"


def main():
    print("=" * 50)
    print("       🔐 Password Generator Tool")
    print("          SoftGrowTech – Task 2")
    print("=" * 50)

    while True:
        print("\n⚙️  Configure your password:\n")

        length = get_positive_int(
            "  Enter desired password length (4–128): ", min_val=4, max_val=128
        )

        use_letters = get_yes_no("  Include letters (a-z, A-Z)?  [y/n]: ")
        use_numbers = get_yes_no("  Include numbers (0-9)?        [y/n]: ")
        use_special = get_yes_no("  Include special characters?   [y/n]: ")

        if not (use_letters or use_numbers or use_special):
            print("\n  ❌ You must select at least one character type. Try again.")
            continue

        how_many = get_positive_int(
            "  How many passwords to generate? (1–20): ", min_val=1, max_val=20
        )

        print("\n" + "=" * 50)
        print(f"  ✨ Generated Password(s):")
        print("=" * 50)

        for i in range(how_many):
            pwd = generate_password(length, use_letters, use_numbers, use_special)
            strength = password_strength(pwd)
            print(f"\n  [{i + 1}] {pwd}")
            print(f"       Strength: {strength}")

        print("\n" + "=" * 50)

        again = get_yes_no("\n🔄 Generate more passwords? [y/n]: ")
        if not again:
            print("\n✅ Thank you for using the Password Generator!")
            print("   Stay secure! 🛡️\n")
            break


if __name__ == "__main__":
    main()
