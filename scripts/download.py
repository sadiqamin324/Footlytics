
from pathlib import Path
import kagglehub
import shutil

# Download the dataset from Kaggle
path = kagglehub.dataset_download(
    "martj42/international-football-results-from-1872-to-2017"
)

source_dir = Path(path)
destination_dir = Path("data")
destination_dir.mkdir(exist_ok=True)

# Copy the four required CSV files into our project
files = [
    "results.csv",
    "goalscorers.csv",
    "shootouts.csv",
    "former_names.csv",
]

for filename in files:
    source_file = source_dir / filename

    if not source_file.exists():
        raise FileNotFoundError(
            f"{filename} was not found in {source_dir}"
        )

    shutil.copy2(source_file, destination_dir / filename)
    print(f"Copied: {filename}")

print(f"\nDataset files are available in: {destination_dir.resolve()}")
