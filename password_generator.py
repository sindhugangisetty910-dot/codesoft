import secrets
import string


def get_length(min_length=4):
    while True:
        try:
            length = int(input(f"Enter desired password length (minimum {min_length}): ").strip())
            if length >= min_length:
                return length
            print(f"Length must be at least {min_length}.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_complexity():
    print("\nChoose password complexity:")
    print("1. Simple (letters only)")
    print("2. Medium (letters + digits)")
    print("3. Strong (letters + digits + symbols)")

    while True:
        choice = input("Enter choice (1-3): ").strip()
        if choice in ("1", "2", "3"):
            return choice
        print("Invalid choice. Please enter 1, 2, or 3.")


def generate_password(length, complexity):
    groups = [string.ascii_lowercase, string.ascii_uppercase]
    if complexity in ("2", "3"):
        groups.append(string.digits)
    if complexity == "3":
        groups.append(string.punctuation)

    pool = "".join(groups)

    # Guarantee at least one character from each chosen group
    password_chars = [secrets.choice(group) for group in groups]
    password_chars.extend(secrets.choice(pool) for _ in range(length - len(password_chars)))

    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def ask_again():
    while True:
        answer = input("\nGenerate another password? (y/n): ").strip().lower()
        if answer in ("y", "n"):
            return answer == "y"
        print("Please enter 'y' for yes or 'n' for no.")


def main():
    while True:
        print("\n===== PASSWORD GENERATOR =====")
        length = get_length()
        complexity = get_complexity()
        password = generate_password(length, complexity)

        print(f"\nGenerated Password ({length} chars): {password}")

        if not ask_again():
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
