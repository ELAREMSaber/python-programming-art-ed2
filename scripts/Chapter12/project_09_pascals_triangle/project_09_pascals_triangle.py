"""Generating Pascal's Triangle and displaying it in centered form"""

def generate_pascals_triangle(rows):
    """
    Generate Pascal's Triangle up to the specified number of rows.
    Return the result as a list of rows.
    """
    triangle = []

    for row_index in range(rows):
        # Each row begins and ends with 1.
        row = [1] * (row_index + 1)

        # Compute the interior values from the previous row.
        for col_index in range(1, row_index):
            row[col_index] = (
                triangle[row_index - 1][col_index - 1]
                + triangle[row_index - 1][col_index]
            )

        triangle.append(row)

    return triangle

def print_triangle(triangle):
    """
    Display Pascal's Triangle in a centered and readable form.
    """
    if not triangle:
        return

    last_row_width = len("   ".join(map(str, triangle[-1])))

    for row in triangle:
        row_text = "   ".join(map(str, row))
        print(row_text.center(last_row_width))

def main():
    """
    Ask the user for the number of rows,
    generate Pascal's Triangle, and display it.
    """
    try:
        rows = int(input("Enter the number of rows for Pascal's Triangle: "))

        if rows <= 0:
            print("Please enter an integer greater than 0.")
            return

        triangle = generate_pascals_triangle(rows)

        print()
        print_triangle(triangle)
        print()
        print("Each row gives the coefficients of the expansion of (a + b)^n,")
        print("where n is the row index starting from 0.")

    except ValueError:
        print("Invalid input. Please enter an integer.")

if __name__ == "__main__":
    main()
