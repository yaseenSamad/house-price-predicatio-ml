"""Regression metrics built from scratch with NumPy (no scikit-learn).

All take y_true (real values) and y_pred (model guesses) of the same length.
"""

import numpy as np


def mae(y_true, y_pred):
    """Mean Absolute Error: average size of the miss, ignoring direction."""
    return np.mean(np.abs(y_pred - y_true))


def mse(y_true, y_pred):
    """Mean Squared Error: average of squared misses (what training minimises)."""
    return np.mean((y_pred - y_true) ** 2)


def rmse(y_true, y_pred):
    """Root Mean Squared Error: typical miss in the label's own units."""
    return np.sqrt(mse(y_true, y_pred))


def r2_score(y_true, y_pred):
    """R²: share of the price differences the model explains.

    1 = perfect, 0 = no better than always guessing the average, < 0 = worse.
    """
    model_error = np.sum((y_true - y_pred) ** 2)
    baseline_error = np.sum((y_true - np.mean(y_true)) ** 2)
    return 1 - model_error / baseline_error
