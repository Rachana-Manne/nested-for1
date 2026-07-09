# Write a Python script that uses nested for loops to print a 5x5 grid of asterisks (*) and dots (.), alternating between the two in a checkerboard pattern.
# 5x5 checkerboard pattern using nested loops

# Outer loop controls the rows of the grid
for row in range(5):
    # Inner loop controls the columns of the grid
    for col in range(5):
        # The sum of row and col determines whether to print * or .
        # If (row + col) is even, print an asterisk (*)
        # If (row + col) is odd, print a dot (.)
        if (row + col) % 2 == 0:
            print("*", end=" ")
        else:
            print(".", end=" ")
    # After finishing one row, move to the next line
    print()  

