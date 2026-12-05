import numpy as np

def bigram_probabilities(tokens: list) -> dict:
    """
    Returns a dictionary with vocab, counts, and probabilities.
    """
    # Write code here
    vocab = sorted(set(tokens))
    V = len(vocab)
    lookup = {}
    for i,token in enumerate(vocab):
        lookup[f"{token}"] = i

    C = np.zeros((V,V), dtype=int)

    for k in range(len(tokens)-1):
        C[lookup[tokens[k]]][lookup[tokens[k+1]]] += 1

    Prob = (C + 1) / (np.sum(C,keepdims=True, axis = 1) + V)

    return {"vocab":vocab, "counts": C, "probabilities": Prob}