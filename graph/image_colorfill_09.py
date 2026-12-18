def image_colorfill(image, sr, sc, color):   
    main_color = image[sr][sc] 

    if main_color == color:
        return image

    stack = [(sr, sc)]
    
    image[sr][sc] = color

    while stack:
        row, column = stack.pop()

        neighbors = [(row - 1, column),
                     (row + 1, column),
                     (row, column - 1),
                     (row, column + 1)
                      ]


        for r, c in neighbors:
            if 0 <= r < len(image) and 0 <= c < len(image[0]):
                if image[r][c] == main_color:
                    image[r][c] = color
                    stack.append((r, c))
    return image
