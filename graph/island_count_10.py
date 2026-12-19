def dfs(matrix, row, column):
    stack =[(row, column)]
    
    matrix[row][column] = 2

    while stack:
        row, column = stack.pop()

        neighbors = [
            (row - 1, column),
            (row + 1, column),
            (row, column - 1),
            (row, column + 1)
        ]

        for r, c in neighbors:
            if 0 <= r < len(matrix) and 0 <= c < len(matrix[0]):
                if matrix[r][c] == 1:
                    matrix[r][c] = 2
                    stack.append((r,c))




def island_count(matrix):
    if not matrix:
        return 0
    
    counter_island = 0

    for row in range(len(matrix)):
        for column in range(len(matrix[0])):

            if matrix[row][column] == 1:
                counter_island += 1

                dfs(matrix, row, column)

    return counter_island