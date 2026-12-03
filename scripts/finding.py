import pandas as pd
from pathlib import Path

data_dir = Path("data")

files = [
    # "results.csv",
    # "goalscorers.csv",
    "shootouts.csv",
    # "former_names.csv",
]

for filename in files:
    df = pd.read_csv(data_dir / filename)

    
    # print(f"File: {filename}")
    print(f"Rows: {len(df):}")
    # print(f"Columns: {list(df.columns)}")
    # print(f"Types are: {df.dtypes}", sep="\t")
    print(df.head(2).to_string(index=False))
    print(df[df["home_team"].str.contains("land Islands", na=False)]["home_team"].unique())