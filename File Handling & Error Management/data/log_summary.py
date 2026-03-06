
#reads sample.log, summarizes it, and writes report to output/log_summary.txt


from pathlib import Path
from collections import Counter

#where is context manager? 
#It is used in the read_lines and write_report functions to safely open and close files.

# -------- Custom Exceptions --------
#inheriting from Exception allows us to create specific error types that can be caught and handled separately in the code. 
#It also provides a clear structure for our error handling, making it easier to understand and maintain.
class LogSummaryError(Exception):
    """Base error for log summary script."""

class EmptyLogError(LogSummaryError):
    """Raised when the log file is empty."""


class InvalidLogLineError(LogSummaryError):
    """Raised when a log line doesn't look like expected."""


def read_lines(path: Path) -> list[str]:
    """
    Uses a context manager (with) to safely read a text file.
    Returns list of lines.
    """
    with path.open("r", encoding="utf-8") as f:
        return f.readlines() 
    #equivalent to:
    # f = path.open("r", encoding="utf-8")
    # try:  
    #     return f.readlines()
    # finally:
    #     f.close()


def summarize(lines: list[str]) -> dict:
    """
    Input: list of log lines
    Does: counts log levels and top words
    Returns: summary dict
    Raises: EmptyLogError / InvalidLogLineError
    """
    if not lines:
        raise EmptyLogError("Log file has 0 lines.")

    level_counts = {"INFO": 0, "WARN": 0, "ERROR": 0}
    word_counts = Counter()

    for i, line in enumerate(lines, start=1):
        line = line.strip()
        if line == "":
            # skip blank lines, not an error
            continue

        # Simple validation: we expect " INFO " / " WARN " / " ERROR " somewhere
        if not any(f" {lvl} " in line for lvl in level_counts):
            raise InvalidLogLineError(f"Line {i} does not contain INFO/WARN/ERROR: {line}")

        # Count levels
        for lvl in level_counts:
            if f" {lvl} " in line:
                level_counts[lvl] += 1

        # Count words (very basic tokenization)
        word_counts.update(line.split())

    return {
        "total_lines": len(lines),
        "level_counts": level_counts,
        "top_words": word_counts.most_common(8),
    }


def write_report(path: Path, summary: dict) -> None:
    """
    Uses a context manager (with) to safely write a text file.
    Returns None.
    """
    with path.open("w", encoding="utf-8") as f:
        f.write("Log Summary Report\n")
        f.write("==================\n\n")
        f.write(f"Total lines: {summary['total_lines']}\n\n")

        f.write("Level counts:\n")
        for lvl, count in summary["level_counts"].items():
            f.write(f"  {lvl}: {count}\n")

        f.write("\nTop words:\n")
        for word, count in summary["top_words"]:
            f.write(f"  {word}: {count}\n")


def main() -> None:
    base_dir = Path(__file__).resolve().parent  # .../data
    input_path = base_dir / "sample.log"
    output_dir = base_dir / "output"
    output_path = output_dir / "log_summary.txt"

    output_dir.mkdir(exist_ok=True)

    lines = []
    try:
        if not input_path.exists():
            raise FileNotFoundError(f"Missing log file: {input_path}")

        lines = read_lines(input_path)
        summary = summarize(lines)
        write_report(output_path, summary)

        print("Wrote log summary:", output_path)

    except (EmptyLogError, InvalidLogLineError) as e:
        print(f"Log content error: {e}")
        raise
    except FileNotFoundError as e:
        print(f"File error: {e}")
        raise
    except Exception as e:
        print(f"Unexpected error: {e}")
        raise
    finally:
        # finally always runs
        print(f"(finally) lines read: {len(lines)}")


if __name__ == "__main__":
    main()