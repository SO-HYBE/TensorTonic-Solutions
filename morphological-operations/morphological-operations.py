def morphological_op(image: list, kernel: list, operation: str) -> list:
    """
    Returns the eroded or dilated binary image.
    """
    # Write code here
    padding = len(kernel) // 2
    padded_image = [row[:] for row in image]
    padded_image[:0] = [[0] * len(image[0]) for _ in range(padding)]
    padded_image.extend([[0] * len(image[0]) for _ in range(padding)])
    for row in padded_image:
        row.extend([0] * padding)
        row[:0] = [0] * padding

    output = [[0 for j in range(len(image[0]))] for i in range(len(image))]

    for i in range(len(image)):
        for j in range(len(image[0])):
            is_match = all( padded_image[i + kr][j + kc] == 1 for kr in range(len(kernel)) for kc in range(len(kernel)) if kernel[kr][kc] == 1)
            is_dilute = any( padded_image[i + kr][j + kc] == 1 for kr in range(len(kernel)) for kc in range(len(kernel)) if kernel[kr][kc] == 1)
            if operation == "erode":
                if is_match:
                    output[i][j] = 1
                else:
                    output[i][j] = 0
            else:
                if is_dilute:
                    output[i][j] = 1
                else:
                    output[i][j] = 0

    return output