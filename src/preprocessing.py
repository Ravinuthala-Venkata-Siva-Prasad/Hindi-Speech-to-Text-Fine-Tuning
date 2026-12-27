import os 
import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
CLIPS_DIR = DATA_DIR / "clips"
OUTPUT_DIR = DATA_DIR / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

def load_dataset(filename):
    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    df = pd.read_csv(file_path, sep="\t")
    required_columns = ["path", "sentence"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")
    return df

def clean_dataset(df, dataset_name):
    print(f"\nProcessing {dataset_name}")

    initial_count = len(df)
    df = df.dropna(subset=["path","sentence"]).copy()

    df["sentence"]=df["sentence"].astype(str).str.strip()
    df = df[df["sentence"] != ""]
    df = df.drop_duplicates(subset=["path"])
    df["audio_path"] = df["path"].apply(lambda filename:str(CLIPS_DIR / filename))
    df["audio_exists"] = df["audio_path"].apply(lambda path: os.path.isfile(path))
    df = df[df["audio_exists"]].copy()
    df = df[["audio_path", "sentence"]]

    print("Original records:", initial_count)
    print("Usable records:", len(df))
    print("Removed records:", initial_count - len(df))

    return df


def main():
    train_df = clean_dataset(load_dataset("train.tsv"), "Training")
    dev_df = clean_dataset(load_dataset("dev.tsv"), "Validation")
    test_df = clean_dataset(load_dataset("test.tsv"), "Testing")
    train_df.to_csv(OUTPUT_DIR / "train_clean.csv", index=False)
    dev_df.to_csv(OUTPUT_DIR / "dev_clean.csv", index=False)
    test_df.to_csv(OUTPUT_DIR / "test_clean.csv", index=False)

    train_paths = set(train_df["audio_path"])
    dev_paths = set(dev_df["audio_path"])
    test_paths = set(test_df["audio_path"])

    print("\nSplit overlap check:")
    print("Train-Dev:", len(train_paths & dev_paths))
    print("Train-Test:", len(train_paths & test_paths))
    print("Dev-Test:", len(dev_paths & test_paths))

    print("\nProprocessing completed Successfully!")

if __name__== "__main__":
    main()