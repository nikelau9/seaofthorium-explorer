"""Explore how Sea of Thorium serves its data files."""

# %% Download one dataset and look at the response
from pathlib import Path

import pandas as pd
import requests

url = "https://www.seaofthorium.com/index.php/en/download/1"
r = requests.get(url, timeout=60)
print(r.status_code)
print(r.headers.get("Content-Type"))
print(r.headers.get("Content-Disposition"))  # often holds the file name
print(len(r.content), "bytes")

# %% Save the raw bytes (Excel files are binary, not text)
path = Path("data/raw/dataset_1.xlsx")
path.parent.mkdir(parents=True, exist_ok=True)
path.write_bytes(r.content)
print("Saved:", path.resolve())

# %% Open it with pandas and look at the columns
df = pd.read_excel(path)
print(df.shape)
print(list(df.columns))
print(df.head())
