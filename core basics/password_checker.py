#Password checker:

def check_password(password: str) -> dict:
    """_summary_
    Returns a dictionary indicating whether the password is strong or not based on the following criteria:
    - At least 8 characters long
    - Contains at least one uppercase letter
    - Contains at least one lowercase letter
    - Contains at least one digit
    - Contains at least one special character (e.g., !@#$%^&*)
    """
    pw = password.strip()

    rules = {
        "length>=8": len(pw) >= 8,
        "has_lowercase": any(ch.islower() for ch in pw), # any() returns True if at least one element of the iterable is true. If the iterable is empty, it returns False.
        "has_uppercase": any(ch.isupper() for ch in pw),
        "has_digit": any(ch.isdigit() for ch in pw),
        "has_special": any((not ch.isalnum()) for ch in pw),
        # alternative special check:
        # "has_special": any(ch in SPECIALS for ch in pw),
    }

    score = sum(1 for passed in rules.values() if passed) 
    #sum() adds up the values in the iterable. Here, we use a generator expression to count how many rules passed.

    passed_rules = [name for name, ok in rules.items() if ok]
    failed_rules = [name for name, ok in rules.items() if not ok]

    return {
        "score": score,
        "passed_rules": passed_rules,
        "failed_rules": failed_rules,
    }


def strength_message(score: int) -> str:
    """_summary_
    Returns a message indicating the strength of the password based on the score.
    """
    if score == 5:
        return "Strong password"
    elif score >= 3:
        return "Medium strength password"
    else:
        return "Weak password"
    

def main() -> None: #None indicates that this function does not return any value., -> is a type hint indicating the return type of the function.
    """_summary_
    Main function to run the password checker.
    """
    print("Welcome to the Password Strength Checker!")
    while True:
        password = input("Enter a password to check (or 'exit' to quit): ")
        if password.lower() == 'exit':
            print("Goodbye!")
            break
        if password.strip() == "":
            print("Empty input. Try again.\n")
            continue
        result = check_password(password)
        print(f"Password strength: {strength_message(result['score'])}\n")
        print(f"Passed rules: {', '.join(result['passed_rules'])}\n")
        print(f"Failed rules: {', '.join(result['failed_rules'])}\n")
        print()  # Print a blank line for better readability
        
if __name__ == "__main__":
    main()
    
#to run on terminal:
#python password_checker.py