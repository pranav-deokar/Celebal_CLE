"""Week 4: separate configuration, I/O and transformation."""
from pathlib import Path
import pandas as pd
from .ingestion import read_file, normalize, clean


def run_pipeline(source: Path, destination: Path) -> pd.DataFrame:
    result = clean(normalize(read_file(source)))
    if result.empty:
        raise ValueError('No valid trips remain')
    result.to_parquet(destination, index=False)
    return result
