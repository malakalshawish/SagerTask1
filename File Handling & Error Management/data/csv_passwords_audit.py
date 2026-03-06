
#reads passwords.csv, audits them, and writes report to output/password_audit_report.csv
#input: passwords.csv
#output: output/password_audit_report.csv 


from pathlib import Path
import pandas as pd

# -------- Custom Exceptions --------
class AuditError(Exception):
    """Base error for audit script."""


class InputFileMissing(AuditError):
    """Raised when the input CSV is missing."""


class InvalidCSVFormat(AuditError):
    """Raised when CSV columns are missing."""


def score_password(pw: str, min_len: int = 8) -> int:
    pw = (pw or "").strip()
    rules = [
        len(pw) >= min_len,
        any(c.islower() for c in pw),
        any(c.isupper() for c in pw),
        any(c.isdigit() for c in pw),
        any(not c.isalnum() for c in pw),
    ]
    return sum(rules)


def label(score: int) -> str:
    labels = ["VERY WEAK", "WEAK", "OK", "STRONG", "VERY STRONG", "ELITE"]
    return labels[min(score, 5)]


def main() -> None:
    base_dir = Path(__file__).resolve().parent          # .../data
    input_path = base_dir / "passwords.csv"
    output_dir = base_dir / "output"
    output_path = output_dir / "password_audit_report.csv"

    output_dir.mkdir(exist_ok=True)

    df = None
    try:
        if not input_path.exists():
            raise InputFileMissing(f"Input CSV not found: {input_path}")

        df = pd.read_csv(input_path)

        required = {"user", "password"}
        if not required.issubset(df.columns):
            raise InvalidCSVFormat(f"CSV must contain columns {sorted(required)}. Found: {list(df.columns)}")

        df["score"] = df["password"].apply(lambda x: score_password(x, min_len=8))
        df["label"] = df["score"].apply(label)
        df["acceptable"] = df["score"] >= 3

        report_df = df[["user", "score", "label", "acceptable"]]
        report_df.to_csv(output_path, index=False)

        print("Report written:", output_path)

    except AuditError as e:
        print(f"Audit error: {e}")
        raise  
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise
    finally:
        # finally always runs
        if df is not None:
            print(f"(finally) processed rows: {len(df)}")
        else:
            print("(finally) no data processed")


if __name__ == "__main__":
    main()