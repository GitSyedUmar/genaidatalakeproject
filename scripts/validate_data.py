
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "sample"

files = [
    "customers.csv",
    "products.csv",
    "transactions.csv"
]

for filename in files:

    file_path = DATA_DIR / filename

    df = pd.read_csv(file_path)

    print("\n------------------------------")
    print(f"Dataset: {filename}")
    print("------------------------------")

    print("Rows:", len(df))
    print("Columns:", list(df.columns))

    print("\nFirst 5 records:")
    print(df.head())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())