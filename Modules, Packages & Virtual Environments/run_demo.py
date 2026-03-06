
# This script serves as the command-line interface (CLI) for a password auditing application. 
#It orchestrates the loading of configuration settings, setting up logging, reading passwords from 
#a CSV file, evaluating their strength against defined policies, and writing a report with the results. 
#The script handles various exceptions that may arise during these processes and logs relevant information 
#for debugging and auditing purposes.

import os
import subprocess

def main() -> None:
    os.environ["INPUT_CSV"] = "data/passwords.csv"
    os.environ["OUTPUT_DIR"] = "output"
    os.environ["MIN_LEN"] = "8"
    os.environ["REQUIRE_DIGIT"] = "true"
    os.environ["REQUIRE_SPECIAL"] = "true"
    os.environ["LOG_LEVEL"] = "INFO"

    subprocess.run(["python", "audit_cli.py"], check=False)


if __name__ == "__main__":
    main()