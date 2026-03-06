
#created a configured logging.logger that prints timestamped logs
#why its needed: A configured logger provides a consistent and structured way to output log messages, which can be crucial for debugging and monitoring the application's behavior.
#By including timestamps and log levels, it becomes easier to trace the sequence of events and identify issues when they arise. 
#Additionally, using a logger allows for more flexible log management, such as directing logs to different outputs (console, files, etc.) and adjusting the verbosity without changing the codebase.
import logging

#setup_logger initializes a logger named "audit" with a specified log level and a stream handler that formats 
#log messages with timestamps, log levels, and the message content. It ensures that multiple handlers are not added if the logger is set up multiple times.
#prints timestamped logs
def setup_logger(level: str) -> logging.Logger:
    logger = logging.getLogger("audit")
    logger.setLevel(level.upper()) #controls what gets printed

    if not logger.handlers: #prevents duplicate logging handlers on repeated calls 
        handler = logging.StreamHandler() #logs to terminal 
        formatter = logging.Formatter(
            fmt="%(asctime)s | %(levelname)s | %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler) #attached handler to logger

    return logger

#whats a handler? A logging handler is a component of the logging system that determines where log messages are sent.
#In this case, StreamHandler sends log messages to the console (standard output).

