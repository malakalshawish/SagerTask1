
#handles all csv  read/write

#why doesnt it have a context manager? A context manager is typically used for managing resources that need to be properly acquired and released, 
#such as file handles or database connections. In this case, the read_passwords function uses pandas to read a CSV file, 
#which internally manages file resources and does not require explicit handling of file opening and closing. 
#Similarly, the write_report function uses pandas to write a DataFrame to a CSV file, which also manages its own resources. 
#Therefore, there is no need for an explicit context manager in this code since the resource management is handled by the pandas library itself.



from pathlib import Path
import pandas as pd

class CSVFormatError(Exception):
    pass

def read_passwords(input_csv: str) -> pd.DataFrame:
    path = Path(input_csv)

    if not path.exists():
        raise FileNotFoundError(f"Input CSV not found: {path}")

    df = pd.read_csv(path)

    required = {"user", "password"}
    if not required.issubset(df.columns):
        raise CSVFormatError(f"Missing columns. Required: {sorted(required)} Found: {list(df.columns)}")

    return df


def write_report(df_report: pd.DataFrame, output_dir: str) -> Path:
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    out_path = out_dir / "password_audit_report.csv"
    df_report.to_csv(out_path, index=False)
    return out_path