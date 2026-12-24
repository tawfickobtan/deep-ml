def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    a_t = [[0] * len(a) for i in range(len(a[0]))] 

    for r in range(len(a)):
        for c in range(len(a[0])):
            a_t[c][r] = a[r][c]
        
    return a_t
    