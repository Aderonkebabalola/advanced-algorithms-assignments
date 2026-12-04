# Advanced Algorithms - Assignment 2
# 9 x 9 Sudoku
# Question 1: Check the puzzle
# Question 2(a): Solve with backtracking
# Question 2(b): Solve with constraint propagation

puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

numbers = set(range(1, 10))


def get_all_groups():
    """Create the rows, columns and 3x3 boxes."""
    groups = []

    # Rows
    for row in range(9):
        groups.append([(row, col) for col in range(9)])

    # Columns
    for col in range(9):
        groups.append([(row, col) for row in range(9)])

    # 3x3 boxes
    for start_row in range(0, 9, 3):
        for start_col in range(0, 9, 3):
            box = []
            for row in range(start_row, start_row + 3):
                for col in range(start_col, start_col + 3):
                    box.append((row, col))
            groups.append(box)

    return groups


groups = get_all_groups()


def check_sudoku(grid):
    """Question 1: Check the size and starting numbers of the puzzle."""
    if len(grid) != 9:
        return False

    for row in grid:
        if len(row) != 9:
            return False

        for value in row:
            if value not in range(10):
                return False

    # Check that given numbers do not repeat in a row, column or box.
    for group in groups:
        found_numbers = []

        for row, col in group:
            value = grid[row][col]
            if value != 0:
                found_numbers.append(value)

        if len(found_numbers) != len(set(found_numbers)):
            return False

    return True


def get_candidates(grid, row, col):
    """Find the numbers that can legally go into an empty cell."""
    used = set(grid[row])

    # Numbers already used in this column
    for r in range(9):
        used.add(grid[r][col])

    # Numbers already used in this 3x3 box
    first_row = (row // 3) * 3
    first_col = (col // 3) * 3

    for r in range(first_row, first_row + 3):
        for c in range(first_col, first_col + 3):
            used.add(grid[r][c])

    return numbers - used


def find_empty(grid):
    """Return the position of the first empty cell."""
    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                return row, col

    return None


def print_grid(grid):
    """Display the Sudoku grid."""
    for row in range(9):
        if row in (3, 6):
            print("------+-------+------")

        line = []
        for col in range(9):
            value = grid[row][col]
            line.append(str(value) if value != 0 else ".")

            if col in (2, 5):
                line.append("|")

        print(" ".join(line))


# QUESTION 2(a): BACKTRACKING
def solve_with_backtracking(grid):
    empty_cell = find_empty(grid)

    # If there is no empty cell, the puzzle is solved.
    if empty_cell is None:
        return True

    row, col = empty_cell
    possible_numbers = get_candidates(grid, row, col)

    for number in sorted(possible_numbers):
        grid[row][col] = number

        if solve_with_backtracking(grid):
            return True

        # The number did not work, so remove it and try another one.
        grid[row][col] = 0

    return False


# QUESTION 2(b): CONSTRAINT PROPAGATION
def fill_forced_numbers(grid):
    """Fill naked singles and hidden singles until no more are found."""
    made_change = True

    while made_change:
        made_change = False

        # Naked single: a cell has only one possible number.
        for row in range(9):
            for col in range(9):
                if grid[row][col] == 0:
                    choices = get_candidates(grid, row, col)

                    if len(choices) == 0:
                        return False

                    if len(choices) == 1:
                        grid[row][col] = choices.pop()
                        made_change = True

        # Hidden single: a number has only one possible position in a group.
        for group in groups:
            existing = set()

            for row, col in group:
                if grid[row][col] != 0:
                    existing.add(grid[row][col])

            for number in numbers - existing:
                possible_cells = []

                for row, col in group:
                    if grid[row][col] == 0:
                        if number in get_candidates(grid, row, col):
                            possible_cells.append((row, col))

                if len(possible_cells) == 0:
                    return False

                if len(possible_cells) == 1:
                    row, col = possible_cells[0]
                    grid[row][col] = number
                    made_change = True

    return True


def choose_cell_with_fewest_choices(grid):
    """Choose the empty cell with the fewest possible numbers (MRV)."""
    selected_cell = None
    selected_choices = None

    for row in range(9):
        for col in range(9):
            if grid[row][col] == 0:
                choices = get_candidates(grid, row, col)

                if selected_choices is None or len(choices) < len(selected_choices):
                    selected_cell = (row, col)
                    selected_choices = choices

    return selected_cell, selected_choices


def solve_with_constraint_propagation(grid):
    # First fill any numbers that can be worked out from the rules.
    if not fill_forced_numbers(grid):
        return False

    empty_cell = find_empty(grid)

    if empty_cell is None:
        return True

    # If some cells remain, use MRV to choose the most restricted cell.
    cell, choices = choose_cell_with_fewest_choices(grid)

    if not choices:
        return False

    row, col = cell

    for number in sorted(choices):
        # Work on a copy so that a failed attempt does not affect this grid.
        test_grid = [line[:] for line in grid]
        test_grid[row][col] = number

        if solve_with_constraint_propagation(test_grid):
            for r in range(9):
                grid[r] = test_grid[r][:]
            return True

    return False


def main():
    print("QUESTION 1: CHECK THE SUDOKU")
    if check_sudoku(puzzle):
        print("The puzzle is a valid standard Sudoku.")
    else:
        print("The puzzle is not a valid standard Sudoku.")
        return

    print("\nQUESTION 2(a): BACKTRACKING")
    first_grid = [row[:] for row in puzzle]

    if solve_with_backtracking(first_grid):
        print_grid(first_grid)
    else:
        print("No solution was found.")

    print("\nQUESTION 2(b): CONSTRAINT PROPAGATION")
    second_grid = [row[:] for row in puzzle]

    if solve_with_constraint_propagation(second_grid):
        print_grid(second_grid)
    else:
        print("No solution was found.")


if __name__ == "__main__":
    main()
