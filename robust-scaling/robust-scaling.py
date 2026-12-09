def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    # Write code here
    sorted_vals = sorted(values)
    n = len(values)
    x_scaled = []
    def median(vals):
        if not vals: return 0
        mid = len(vals) // 2
        if len(vals) % 2 == 1:
            return vals[mid]
        return (vals[mid - 1] + vals[mid]) / 2
    q2 = median(sorted_vals)
    q1 = median(sorted_vals[:n // 2])
    if n % 2 ==1:
        q3 = median(sorted_vals[(n // 2) + 1: ])
    else:
        q3 = median(sorted_vals[n // 2 : ])
    for x in values:
        if q3 - q1 == 0:
            x_scaled.append((x - q2))
        else:
            x_scaled.append((x - q2) / (q3 - q1))

    return x_scaled