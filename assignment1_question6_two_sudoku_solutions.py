"""
Assignment 1 – Question 6
4 x 4 Sudoku solver using backtracking.

This program finds and displays TWO valid solutions for the puzzle.
It uses only Python's standard library.
"""

# 0 represents an empty cell.
puzzle = [
    [1, 0, 0, 4],
    [0, 4, 1, 0],
    [0, 1, 4, 0],
    [4, 0, 0, 1]
]

SIZE = 4
BOX_SIZE = 2
solutions = []


def is_valid(grid, row, col, number):
    """Return True if number can be placed in this cell."""

    # Check the row.
    for c in range(SIZE):
        if grid[row][c] == number:
            return False

    # Check the column.
    for r in range(SIZE):
        if grid[r][col] == number:
            return False

    # Check the 2 x 2 subgrid.
    start_row = (row // BOX_SIZE) * BOX_SIZE
    start_col = (col // BOX_SIZE) * BOX_SIZE

    for r in range(start_row, start_row + BOX_SIZE):
        for c in range(start_col, start_col + BOX_SIZE):
            if grid[r][c] == number:
                return False

    return True


def find_empty_cell(grid):
    """Find the next empty cell. Return None if the grid is complete."""
    for row in range(SIZE):
        for col in range(SIZE):
            if grid[row][col] == 0:
                return row, col
    return None


def solve_sudoku(grid):
    """
    Solve the puzzle by backtracking.
    Save solutions until two valid solutions have been found.
    """
    # Stop searching once we have found two solutions.
    if len(solutions) == 2:
        return

    empty_cell = find_empty_cell(grid)

    # No empty cells means we have found a complete solution.
    if empty_cell is None:
        solutions.append([row[:] for row in grid])
        return

    row, col = empty_cell

    # Try each possible number from 1 to 4.
    for number in range(1, SIZE + 1):
        if is_valid(grid, row, col, number):
            grid[row][col] = number

            # Continue solving the remaining empty cells.
            solve_sudoku(grid)

            # Backtrack: undo the choice before trying another number.
            grid[row][col] = 0

            if len(solutions) == 2:
                return


def print_grid(grid):
    """Display a Sudoku grid neatly."""
    for row_index, row in enumerate(grid):
        print(" ".join(str(number) for number in row))
        if row_index == 1:
            print("-----")


# Run the solver.
solve_sudoku(puzzle)

print("Original Sudoku puzzle:")
print_grid(puzzle)

print(f"\nNumber of solutions displayed: {len(solutions)}")

for index, solution in enumerate(solutions, start=1):
    print(f"\nSolution {index}:")
    print_grid(solution)

if not solutions:
    print("\nNo valid solution was found.")
elif len(solutions) < 2:
    print("\nOnly one valid solution was found.")
else:
    print("\nTwo valid solutions have been found.")
