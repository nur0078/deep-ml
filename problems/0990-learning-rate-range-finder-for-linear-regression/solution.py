import numpy as np

def lr_range_finder(X, y, w0, a, b, n_steps):
    X = np.array(X, dtype=float)
    y = np.array(y, dtype=float)
    w = np.array(w0, dtype=float).copy()
    n = len(y)

    losses = []
    for i in range(n_steps):
        t = i / (n_steps - 1) if n_steps > 1 else 0
        lr = 10 ** (a + (b - a) * t)

        err = X @ w - y
        grad = (2 / n) * X.T @ err
        w = w - lr * grad

        losses.append(float(np.mean((X @ w - y) ** 2)))

    return losses