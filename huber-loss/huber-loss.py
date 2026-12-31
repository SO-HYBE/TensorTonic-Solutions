import numpy as np

def huber_loss(y_true: list, y_pred: list, delta: float = 1.0) -> float:
    """
    Returns the loss as a float.
    """
    # Write code here
    y_true = np.asarray(y_true, dtype = float)
    y_pred = np.asarray(y_pred, dtype = float)
    e = y_true - y_pred
    abs_e = np.abs(e)
    return float(np.mean(np.where(abs_e <= delta, 0.5 * e**2, abs_e * delta - 0.5 * delta**2)))

    