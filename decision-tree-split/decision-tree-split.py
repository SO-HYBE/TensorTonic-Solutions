def decision_tree_split(X: list, y: list) -> list:
    """
    Returns the best feature index and threshold.
    """
    # Write code here
    def gini(labels):
        classes = set(labels)
    
        total = 0
        for c in classes:
            class_count = 0
            for i in range(len(labels)):
                if labels[i] == c:
                    class_count += 1
            total += (class_count / len(labels)) ** 2
        return 1 - total

    gini_s = gini(y)
    best_gain = -1
    best_result = []
    for j in range(len(X[0])):
        vals = sorted(set(row[j] for row in X))
        for i in range(len(vals)-1):
            t = (vals[i] + vals[i+1]) / 2
            left = []
            right = []
            for r in range(len(X)):
                if X[r][j] <= t:
                    left.append(y[r])
                else:
                    right.append(y[r])
            gini_split = (len(left) / len(X)) * (gini(left)) + (len(right) / len(X)) *gini(right)

            ig = gini_s - gini_split
            if ig > best_gain:
                best_gain = ig
                best_result = [j, t]
    return best_result