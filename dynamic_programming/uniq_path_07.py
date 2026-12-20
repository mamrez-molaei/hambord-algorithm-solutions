def unique_paths_count(grid):

    rows = len(grid)
    cols = len(grid[0])

    if grid[0][0] == 1 or grid[rows - 1][cols - 1] == 1:
        return 0

    dp = []

    # Initialize DP matrix
    for row in range(rows):
        new_row = []

        for col in range(cols):
            new_row.append(0)

        dp.append(new_row)


    dp[0][0] = 1

    #main algorithm
    for row in range(rows):
        for col in range(cols):

            if grid[row][col] == 1:
                dp[row][col] = 0
                continue

            if row > 0:
                dp[row][col] += dp[row - 1][col]

            if col > 0:
                dp[row][col] += dp[row][col - 1]

    return dp[rows - 1][cols - 1]