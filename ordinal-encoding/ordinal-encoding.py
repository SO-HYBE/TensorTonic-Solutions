def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    ranks = {cat: i for i, cat in enumerate(ordering)}

    return[ranks[val] for val in values]