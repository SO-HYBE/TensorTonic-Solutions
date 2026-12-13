def maxpool_forward(X: list, pool_size: int, stride: int) -> list:
    """
    Returns the maximum value from every pooling window.
    """
    # Write code here
    H_in = len(X)
    W_in = len(X[0])

    H_out = ((H_in - pool_size) // stride) + 1
    W_out = ((W_in - pool_size) // stride) + 1

    out = [[0 for j in range(W_out)] for i in range(H_out)] 

    for i in range(H_out):
        for j in range(W_out):
            window = []
            for a in range(pool_size):
                for b in range(pool_size):            
                    window.append(X[i * stride + a][j * stride + b])
            out[i][j] = max(window)

    return out