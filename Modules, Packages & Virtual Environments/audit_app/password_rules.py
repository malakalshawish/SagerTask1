
#business logic for password scoring and labeling, as well as checking if a password meets the defined policy requirements.

from dataclasses import dataclass

#contains rule settings
@dataclass(frozen=True)
class Policy:
    min_len: int = 8
    require_digit: bool = True
    require_special: bool = True

#evaluates a password against the defined policy and returns a score based on various criteria
#-> int means the function returns an integer score that represents the strength of the password based on the defined checks.
def score_password(pw: str, policy: Policy) -> int:
    pw = (pw or "").strip()

    checks = [
        len(pw) >= policy.min_len,
        any(c.islower() for c in pw),
        any(c.isupper() for c in pw),
        any(c.isdigit() for c in pw),
        any(not c.isalnum() for c in pw),
    ]
    return sum(checks)

#maps a password score to a human-readable label indicating the strength of the password.
def label(score: int) -> str:
    labels = ["VERY WEAK", "WEAK", "OK", "STRONG", "VERY STRONG", "ELITE"]
    return labels[min(score, 5)]

#determines if a password is acceptable based on its score and the defined policy requirements.
#-> bool means the function returns a boolean value (True or False) indicating whether the password meets the acceptance criteria defined by the policy.
def acceptable(score: int, pw: str, policy: Policy) -> bool:
    pw = (pw or "").strip()

    if score < 3:
        return False
    if policy.require_digit and not any(c.isdigit() for c in pw):
        return False
    if policy.require_special and not any(not c.isalnum() for c in pw):
        return False
    return True

