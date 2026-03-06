from typing import Any

MIN_LEN = 8

def score_password(pw: str, min_len: int = MIN_LEN) -> tuple[int, dict[str, bool]]:
    """_summary_
    Evaluates the strength of a password based on various criteria and returns a score along with the results of each rule.
    """
    rules = {
        "length>=min_len": len(pw) >= min_len,
        "has_lowercase": any(ch.islower() for ch in pw),
        "has_uppercase": any(ch.isupper() for ch in pw),
        "has_digit": any(ch.isdigit() for ch in pw),
        "has_special": any((not ch.isalnum()) for ch in pw),
    }

    score = sum(1 for passed in rules.values() if passed)

    return score, rules

def label(score: int) -> str:
    """_summary_
    Returns a label indicating the strength of the password based on the score.
    """
    if score == 5:
        return "Strong password"
    elif score >= 3:
        return "Medium strength password"
    else:
        return "Weak password"

    
def is_acceptable(score: int, rules: dict[str, bool], *, require_digit: bool = True, require_special: bool = True) -> bool:
    """_summary_
    Determines if a password is acceptable based on its score and specific rules.
    A password is considered acceptable if it has a score of at least 3 and meets the length requirement.
    """
    return score >= 3 and rules["length>=min_len"]

#how this works: the function takes a password and evaluates it against a set of rules to calculate a score. 
#It then uses the score to determine if the password is acceptable based on certain criteria, such as having a minimum 
#score and meeting the length requirement. The function also allows for additional requirements, such as requiring a digit 
#or special character, through keyword-only arguments.
def print_report(rows: list[dict[str, Any]], *, show_failed_only: bool = False) -> None:
    """
    **kwargs-like style via keyword-only option.
    """
    if show_failed_only: 
    #show_failed_only is a boolean parameter that indicates whether to filter the rows to show only those 
    #that are not acceptable. If show_failed_only is True, the function filters the rows to include only those where the "acceptable" key is False.
        rows = [r for r in rows if not r["acceptable"]]

    if not rows: #if no rows to show
        print("Nothing to show.\n")
        return

    print("\nPassword Audit Report")
    for r in rows:
        print(f"- user={r['user']:<10} score={r['score']}/5  {r['label']:<10} acceptable={r['acceptable']}") 
    print("")


def audit_passwords(users: list[str], passwords: list[str], *args, **kwargs) -> list[dict[str, Any]]:
    """
    Demonstrates *args/**kwargs:
    - *args is unused here but shows you can accept extra positional arguments
    - **kwargs lets you pass options down (e.g., require_digit)
    """
    report: list[dict[str, Any]] = []

    # zip demo: pair users with passwords
    # The zip() function takes multiple iterables (in this case, users and passwords) and returns an iterator of tuples, 
    #where the i-th tuple contains the i-th element from each of the input iterables. In this code, it is used to iterate 
    #over both the users and passwords lists simultaneously, allowing us to evaluate each user's password in a single loop.
    
    #it pairs each user with their corresponding password, allowing us to process them together in the loop.
    
    for user, pw in zip(users, passwords):
        score, rules = score_password(pw, min_len=kwargs.get("min_len", MIN_LEN))
        row = {
            "user": user,
            "score": score,
            "label": label(score),
            "acceptable": is_acceptable(
                score,
                rules,
                require_digit=kwargs.get("require_digit", True),
                require_special=kwargs.get("require_special", True),
            ),
        }
        report.append(row)

    return report

def main() -> None:
    """_summary_
    Main function to run the password audit.
    """
    users = ["ali", "sara", "omar", "lina", "hadi"]
    passwords = [
        "abc",           # weak
        "Abcdef12",      # ok but no special
        "Abcdef12!",     # strong
        "12345678",      # weak (no letters)
        "GoodPass#9",    # strong
    ]

    # map demo: scores only
    scores_only = list(map(lambda pw: score_password(pw)[0], passwords))
    #lambda pw: score_password(pw)[0] is an anonymous function that takes a password (pw) as input and returns the first 
    #element of the tuple returned by the score_password function, which is the score of the password. The map() function 
    #applies this lambda function to each password in the passwords list, resulting in a list of scores only.
    
    #anonymous function is a function that is defined without a name. In this case, the lambda function is used to extract 
    #the score from the tuple returned by the score_password function for each password in the passwords list. 
    #The lambda function is defined inline and is not assigned to a variable, making it a convenient way to perform a simple 
    #operation without needing to define a separate named function.
    
    #a map is a built-in function that applies a given function to each item of an iterable (like a list) and returns a map 
    #object (which is an iterator). In this code, the map function is used to apply the lambda function to each password in 
    #the passwords list, resulting in a list of scores only. The map function allows for a concise and efficient way to 
    #transform the list of passwords into a list of their corresponding scores without needing to write an explicit loop

    # filter demo: passwords that reach 4+ score
    strong_passwords = list(filter(lambda pw: score_password(pw)[0] >= 4, passwords))
    #The filter() function constructs an iterator from elements of the passwords list for which the lambda function returns true. 
    #In this case, the lambda function checks if the score of the password (obtained by calling score_password(pw)[0]) is greater 
    #than or equal to 4. The filter function allows for a concise way to filter the list of passwords based on their scores, resulting 
    #in a list of strong passwords that meet the specified criteria.

    # sorted demo: sort users by score descending
    report = audit_passwords(users, passwords, min_len=8, require_digit=True, require_special=True)
    report_sorted = sorted(report, key=lambda r: r["score"], reverse=True)
    #sorted() is a built-in function that returns a new sorted list from the items in an iterable. In this code, it is used to sort the report 
    #list of dictionaries based on the "score" key in descending order (reverse=True). The lambda function serves as the key for sorting, extracting 
    #the score from each dictionary in the report list. This allows us to easily sort the users by their password scores, with the highest 
    #scores appearing first in the sorted report.

    print(f"Scores only (map + lambda): {scores_only}")
    print(f"Strong passwords (filter + lambda): {strong_passwords}")

    print_report(report_sorted)

    # Show only failed ones
    print_report(report_sorted, show_failed_only=True)


if __name__ == "__main__":
    main()