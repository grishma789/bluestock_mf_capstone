
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = PROJECT_ROOT / "data" / "raw"


def load_datasets():
    datasets = {}

    for file in sorted(DATA_PATH.glob("*.csv")):
        if file.name.startswith("live_nav_"):
            continue
        df = pd.read_csv(file)
        datasets[file.stem] = df

        print("=" * 70)
        print("Dataset:", file.name)
        print("Shape:", df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())

        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:", df.duplicated().sum())

    print("\nTotal datasets loaded:", len(datasets))
    return datasets


if __name__ == "__main__":
    load_datasets()
