from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "processed"

def test_no_overlap_between_splits():
    train = set(pd.read_csv(DATA / "train.csv")["text"])
    val   = set(pd.read_csv(DATA / "val.csv")["text"])
    test  = set(pd.read_csv(DATA / "test.csv")["text"])
    assert not (train & val)
    assert not (train & test)
    assert not (val & test)