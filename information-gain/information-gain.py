import numpy as np

def information_gain(y: list, split_mask: list) -> float:
    """
    Returns the information gain as a float.
    """
    # Write code here
    y = np.asarray(y)
    def entropy(vals):   
        values, counts = np.unique(vals, return_counts = True)
        probs = counts / len(vals)
        return - (np.sum(probs * np.log2(probs)))
    Yl = []
    Yr = []
    for i in range(len(split_mask)):
        if split_mask[i] == True:
            Yl.append(y[i])
        else:
            Yr.append(y[i])
    Nl = len(Yl)
    Nr = len(Yr)
    if Nl == 0 or Nr == 0:
        return 0
    N = Nl + Nr
    return entropy(y) - (Nl/N) * entropy(Yl) - (Nr/N) * entropy(Yr)