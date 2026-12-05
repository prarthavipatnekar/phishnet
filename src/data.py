from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from preprocess import clean_text

# Build file paths from this file's location
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "Phishing_Email.csv"
OUT = ROOT / "data" / "processed"
SEED = 42

def load_and_clean():
    # load data, keep the 2 columns we need and rename them to short names
    df = pd.read_csv(RAW)
    df = df[["Email Text", "Email Type"]].rename(
        columns={"Email Text": "text", "Email Type": "label"}
    )

    # Labels to numbers: phishing = 1, safe = 0
    df["label"] = df["label"].map({"Phishing Email": 1, "Safe Email": 0})
    df = df.dropna(subset=["label"])          # drop rows with unknown labels
    df["label"] = df["label"].astype(int)

    # clean every email, then drop empty ones
    df["text"] = df["text"].apply(clean_text)
    df = df[df["text"] != ""]

    # Drop duplicates
    before = len(df)
    df = df.drop_duplicates(subset="text").reset_index(drop=True)
    print(f"Removed {before - len(df)} duplicates, {len(df)} emails left")
    return df


def split(df):
    # split 70% train, 30% temp
    train, temp = train_test_split(
        df, test_size=0.30, stratify=df["label"], random_state=SEED
    )
    # from 30%, keep half for validation, half for test (15% / 15%)
    val, test = train_test_split(
        temp, test_size=0.50, stratify=temp["label"], random_state=SEED
    )
    return train, val, test


def main():
    df = load_and_clean()
    train, val, test = split(df)

    # save and print size and phishing share for each split
    OUT.mkdir(parents=True, exist_ok=True)
    for name, part in [("train", train), ("val", val), ("test", test)]:
        part.to_csv(OUT / f"{name}.csv", index=False)
        print(f"{name:5s}: {len(part):6d} emails, {part['label'].mean():.1%} phishing")


if __name__ == "__main__":
    main()