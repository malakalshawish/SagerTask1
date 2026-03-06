
# This script serves as the command-line interface (CLI) for a password auditing application. 
#It orchestrates the loading of configuration settings, setting up logging, reading passwords from 
#a CSV file, evaluating their strength against defined policies, and writing a report with the results. 
#The script handles various exceptions that may arise during these processes and logs relevant information 
#for debugging and auditing purposes.

import sys
from datetime import datetime

from audit_app.config import load_config
from audit_app.logger_setup import setup_logger
from audit_app.password_rules import Policy, score_password, label, acceptable
from audit_app.csv_io import read_passwords, write_report, CSVFormatError

#-> int means the function returns an integer exit code that indicates the success or failure of the program.
def main() -> int:
    config = load_config() #reads env variables and returns a Config object with the settings
    logger = setup_logger(config.log_level) #creates a configured logging.logger that prints timestamped logs, with the log level specified in the config.

    logger.info("Starting password audit") #.info is used for general informational messages that highlight the progress of the application at a coarse-grained level.
    logger.info(f"Config: input={config.input_csv} output_dir={config.output_dir}")

    try:
        df = read_passwords(config.input_csv) #loads csv

        #create a Policy object based on the configuration settings, which will be used to evaluate the strength of passwords according to the defined rules.
        policy = Policy(
            min_len=config.min_len,
            require_digit=config.require_digit,
            require_special=config.require_special,
        )

        df["score"] = df["password"].apply(lambda pw: score_password(pw, policy))
        df["label"] = df["score"].apply(label)
        df["acceptable"] = df.apply(lambda row: acceptable(row["score"], row["password"], policy), axis=1)

        report_df = df[["user", "score", "label", "acceptable"]].copy()

        out_path = write_report(report_df, config.output_dir)

        now = datetime.now().isoformat(timespec="seconds")
        logger.info(f"Report written to {out_path} at {now}")
        return 0

    except FileNotFoundError as e:
        logger.error(str(e))
        return 2
    except CSVFormatError as e:
        logger.error(f"Bad CSV format: {e}")
        return 3
    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())