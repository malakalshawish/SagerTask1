
#creates or updates the input csv of users/passwords

import os
import pandas as pd

#absolute path to passwords.csv
file_path = "/Users/malakalshawish/Desktop/Sager/Task1 - Python/File Handling & Error Management/data/passwords.csv"

#build small df with 3 rows
new_df = pd.DataFrame([
    {"user": "ali",  "password": "abc"},
    {"user": "sara", "password": "Abcdef12"},
    {"user": "omar", "password": "Abcdef12!"},
])

#if passwords.csv is missing or empty, create it with new_df. Otherwise, read existing, merge with new_df, drop duplicates (keep last), and write back. 
#This way we can add new users without losing old ones.
# create if missing/empty, otherwise merge+dedupe
if (not os.path.exists(file_path)) or os.path.getsize(file_path) == 0:
    new_df.to_csv(file_path, index=False)
else:
    existing = pd.read_csv(file_path)
    combined = pd.concat([existing, new_df], ignore_index=True).drop_duplicates(subset=["user"], keep="last")
    combined.to_csv(file_path, index=False)

print("CSV ready:", file_path)