
from pathlib import Path
from sklearn.datasets import load_breast_cancer
import pandas as pd


ROOT = Path(__file__).resolve().parent.parent
out_dir = ROOT / "data" / "wdbc"
out_dir.mkdir(parents=True, exist_ok=True)
out_path = out_dir / "wdbc.csv"

data = load_breast_cancer(as_frame=True)
df = data.frame
df.to_csv(out_path, index=False)
print(f"Saved to {out_path}")
