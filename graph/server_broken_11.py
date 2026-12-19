from collections import deque


def bfs(matrix, row, column, queue, healthy):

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
                healthy[0] -= 1
                queue.append((r, c))


def server_broken(matrix):
    queue = deque()
    healthy = [0]

    for row in range(len(matrix)):
        for column in range(len(matrix[0])):
            if matrix[row][column] == 2:
                queue.append((row, column))
            elif matrix[row][column] == 1:
                healthy[0] += 1

    minute = 0

    while queue and healthy[0] > 0:
        level_server_count = len(queue)

        for count in range(level_server_count):
            row, column = queue.popleft()
            bfs(matrix, row, column, queue, healthy)

        minute += 1

    if healthy[0] > 0:
        return -1

    return minute

