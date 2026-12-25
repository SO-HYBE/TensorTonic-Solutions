import numpy as np

def gini_impurity(y_left: list, y_right: list) -> float:
    """
    Returns the impurity as a float.
    """
    # Write code here
    y_left = np.asarray(y_left)
    y_right = np.asarray(y_right)
    def gini_help(split):
        total = 0
        values, counts = np.unique(split, return_counts=True)
        probabilities = counts / len(split)
        return 1 - np.sum(probabilities ** 2)
    if (len(y_left) + len(y_right)) == 0:
        return 0.0
    else:
        return len(y_left) / (len(y_left) + len(y_right)) * gini_help(y_left) + len(y_right) / (len(y_left) + len(y_right)) * gini_help(y_right)