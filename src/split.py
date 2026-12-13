"""Train/test split built from scratch with NumPy (no scikit-learn)."""

import numpy as np


def train_test_split(df, test_size=0.2, seed=42):
    """Shuffle the rows, then cut: the first part trains, the rest tests.

    seed makes the shuffle repeatable, so every run gets the same split.
    """
    rng = np.random.default_rng(seed)
    shuffled = rng.permutation(len(df))          # row numbers in random order
    n_test = int(len(df) * test_size)
    test_rows = shuffled[:n_test]
    train_rows = shuffled[n_test:]
    return df.iloc[train_rows].copy(), df.iloc[test_rows].copy()
