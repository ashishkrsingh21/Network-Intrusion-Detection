from pathlib import Path
import fastparquet
import pandas as pd

try : 
    current_dir = Path(__file__).resolve().parent
    project_dir = current_dir.parent
    data_dir  = Path(project_dir) / "data"

except Exception as e:
    print(f"Error while loading {e}")

raw_data_dir = Path(data_dir) / "raw"
datasets = []

print(f"{"="*15} Loading from {raw_data_dir} {"="*15}\n")

for path in raw_data_dir.glob("*.csv"):
    try:
        df = pd.read_csv(path)
        df.columns = df.columns.str.strip()
        df["source_file"] = path.name.split('.')[0]
        print(f"Loaded {path.parts[-1]}")
        datasets.append(df)
    except Exception as e:
        print(f"Error while loading {path.name}: {e}")

merged_df = pd.concat(datasets, ignore_index=True)

try:
    interim_data_dir = Path(data_dir) / "interim"
    interim_data_dir.mkdir(parents=True, exist_ok=True)
    merged_df.to_parquet(interim_data_dir/"merged_df.parquet", index=False)

except Exception as e:
    print(f"Error while saving the combined dataset: {e}")

print(f"\Merged dataset saved at {interim_data_dir/'merged_df.parquet'}")
