import math

def xavier_initialization(W: list, fan_in: int, fan_out: int) -> list:
    """
    Returns the weights mapped to the Xavier uniform range.
    """
    # Write code here
    L = math.sqrt(6/ (fan_in + fan_out))
    new_W = [[0 for j in range(len(W[0]))] for i in range(len(W))]
    for i in range(len(W)):
        for j in range(len(W[0])):
            new_W[i][j] = W[i][j] * 2*L - L

    return new_W