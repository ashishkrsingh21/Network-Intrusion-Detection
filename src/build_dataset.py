from pathlib import Path
import fastparquet
import pyarrow
import pandas as pd

try : 
    CURRENT_DIR = Path(__file__).resolve().parent
    PROJECT_DIR = CURRENT_DIR.parent
    DATA_DIR  = Path(PROJECT_DIR) / "data"

except Exception as e:
    print(f"Error while loading {e}")

RAW_DATA_DIR = Path(DATA_DIR) / "raw"
DATASETS = []

print(f"{"="*15} Loading from {RAW_DATA_DIR} {"="*15}\n")

for path in RAW_DATA_DIR.glob("*.csv"):
    try:
        DATASET = pd.read_csv(path)
        DATASET.columns = DATASET.columns.str.strip()
        DATASET["source_file"] = path.name.split('.')[0]
        print(f"Loaded {path.parts[-1]}")
        DATASETS.append(DATASET)
    except Exception as e:
        print(f"Error while loading {path.name}: {e}")

COMBINED_DATASET = pd.concat(DATASETS, ignore_index=True)

try:
    INTERIM_DATASET_PATH = Path(DATA_DIR) / "interim"
    INTERIM_DATASET_PATH.mkdir(parents=True, exist_ok=True)
    COMBINED_DATASET.to_parquet(INTERIM_DATASET_PATH/"combined_dataset.parquet", index=False)

except Exception as e:
    print(f"Error while saving the combined dataset: {e}")

print(f"\nCombined dataset saved at {INTERIM_DATASET_PATH/'combined_dataset.parquet'}")
