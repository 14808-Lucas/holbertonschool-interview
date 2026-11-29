#!/usr/bin/python3
"""Defines island_perimeter, which measures the perimeter of an island."""


def island_perimeter(grid):
    """Return the perimeter of the island described in grid.

    grid is a list of lists of integers: 0 is water and 1 is land.
    Each land cell adds 1 to the perimeter for every side that touches
    water or the edge of the grid.
    """
    perimeter = 0
    rows = len(grid)
    for i in range(rows):
        cols = len(grid[i])
        for j in range(cols):
            if grid[i][j] != 1:
                continue
            if i == 0 or grid[i - 1][j] != 1:
                perimeter += 1
            if i == rows - 1 or grid[i + 1][j] != 1:
                perimeter += 1
            if j == 0 or grid[i][j - 1] != 1:
                perimeter += 1
            if j == cols - 1 or grid[i][j + 1] != 1:
                perimeter += 1
    return perimeter
