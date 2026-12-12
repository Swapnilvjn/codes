"""Streaming data pipeline example.
Shows generator-based CSV reading, simple imputation and scaling.
"""
from typing import Iterator
import warnings
import pandas as pd
import numpy as np

warnings.filterwarnings('ignore')


def csv_row_generator(path: str, chunksize: int = 1000) -> Iterator[pd.DataFrame]:
    for chunk in pd.read_csv(path, chunksize=chunksize):
        yield chunk


def preprocess_chunk(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    # Simple imputation
    for c in df.select_dtypes(include=[np.number]).columns:
        df[c].fillna(df[c].median(), inplace=True)
    # Feature: mean of numeric columns
    num_cols = df.select_dtypes(include=[np.number]).columns
    if len(num_cols) > 0:
        df['num_mean'] = df[num_cols].mean(axis=1)
    return df


def pipeline(path: str):
    for chunk in csv_row_generator(path):
        processed = preprocess_chunk(chunk)
        # In a real system you'd stream to disk, DB or a feature store
        yield processed


if __name__ == '__main__':
    # Quick demo using synthetic CSV if none provided
    import os
    demo_csv = 'demo_data.csv'
    df = pd.DataFrame({
        'a': np.random.randn(10000),
        'b': np.random.randn(10000),
    })
    df.loc[df.sample(frac=0.1).index, 'a'] = np.nan
    df.to_csv(demo_csv, index=False)

    for i, df_part in enumerate(pipeline(demo_csv)):
        print(f'Chunk {i} shape:', df_part.shape)
