
#loads configuration from environment variables using os.environ, converts them into the right types
#returns a strongly-typed Config object

import os
from dataclasses import dataclass

#a dataclass is a simple way to define a class that primarily stores data.
@dataclass(frozen=True) #to create an immutable config object
class Config:
    input_csv: str
    output_dir: str
    min_len: int
    require_digit: bool
    require_special: bool
    log_level: str

#_helper to convert string env vars to bool, with a default if missing
def _to_bool(value: str, default: bool) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}

#load_config reads specific environment variables, applies type conversions, and returns a Config object with the settings.
#-> Config means the function returns an instance of the Config dataclass, which contains all the configuration settings needed for the application.
#The function uses os.environ.get to read environment variables, providing default values if they are not set. 
#It also uses the _to_bool helper function to convert string representations of boolean values into actual boolean types.
def load_config() -> Config:
    input_csv = os.environ.get("INPUT_CSV", "data/passwords.csv")
    output_dir = os.environ.get("OUTPUT_DIR", "output")
    min_len = int(os.environ.get("MIN_LEN", "8"))
    require_digit = _to_bool(os.environ.get("REQUIRE_DIGIT"), True)
    require_special = _to_bool(os.environ.get("REQUIRE_SPECIAL"), True)
    log_level = os.environ.get("LOG_LEVEL", "INFO")

    return Config(
        input_csv=input_csv,
        output_dir=output_dir,
        min_len=min_len,
        require_digit=require_digit,
        require_special=require_special,
        log_level=log_level,
    )

