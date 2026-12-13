"""Linear Regression built from scratch with NumPy (no scikit-learn).

Training is the guessing game from Phase 3:
    guess -> check (MSE) -> feedback (gradients) -> adjust (w -= learning_rate * gradient)

Features are standardised inside the model, so callers pass raw numbers.
"""

import numpy as np


class LinearRegressionScratch:
    def __init__(self, learning_rate=0.1, epochs=1000):
        # Hyperparameters: our choices, set before training.
        self.learning_rate = learning_rate
        self.epochs = epochs

        # Learned during fit():
        self.weights = None       # one weight per feature
        self.bias = 0.0
        self.means = None         # per-feature mean, for scaling
        self.stds = None          # per-feature std, for scaling
        self.loss_history = []    # MSE after each epoch

    def _scale(self, X):
        """Standardise with the means/stds remembered from training."""
        return (X - self.means) / self.stds

    def fit(self, X, y):
        """Learn weights and bias from training data X (rows x features) and y."""
        X = np.asarray(X, dtype=float)
        y = np.asarray(y, dtype=float)

        # Remember the scaling numbers so predict() can reuse them on new data.
        self.means = X.mean(axis=0)
        self.stds = X.std(axis=0)
        X_scaled = self._scale(X)

        n_rows, n_features = X_scaled.shape
        self.weights = np.zeros(n_features)
        self.bias = 0.0
        self.loss_history = []

        for _ in range(self.epochs):
            errors = X_scaled @ self.weights + self.bias - y        # GUESS + CHECK
            grad_w = (2 / n_rows) * (X_scaled.T @ errors)          # FEEDBACK
            grad_b = 2 * np.mean(errors)
            self.weights -= self.learning_rate * grad_w            # ADJUST
            self.bias -= self.learning_rate * grad_b
            self.loss_history.append(np.mean(errors ** 2))

        return self

    def predict(self, X):
        """Predict prices for raw (unscaled) feature rows."""
        if self.weights is None:
            raise RuntimeError("Call fit() before predict().")
        X = np.asarray(X, dtype=float)
        return self._scale(X) @ self.weights + self.bias
