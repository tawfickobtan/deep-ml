def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b): return -1
    a_b = [[0] * len(b[0]) for i in range(len(a))]

    for r in range(len(a_b)):
        for c in range(len(a_b[0])):
            for i in range(len(a[0])):
                a_b[r][c] += a[r][i] * b[i][c]
    
    return a_b