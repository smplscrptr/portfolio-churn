import pandas as pd
from pathlib import Path
from src.data.load import load_csv

def test_load_csv_roundtrip(tmp_path: Path):
    p = tmp_path / "sample.csv"
    df_in = pd.DataFrame({"a": [1, 3], "b": [2, 4]})
    df_in.to_csv(p,index=False)

    df_out = load_csv(str(p))
    assert list(df_out.columns) == ["a", "b"]
    assert df_out.shape == (2, 2)
    assert df_out["a"].tolist() == [1, 3]