import pandas as pd

# Create a Pandas Series from a list
marks = pd.Series([85, 90, 78, 92, 88])
print("Original Series:")
print(marks)

# Access elements by index
print("\nSecond element:")
print(marks[1])

# Perform arithmetic operations
print("\nAdd 5 to each mark:")
print(marks + 5)

# Filter values
print("\nMarks greater than 85:")
print(marks[marks > 85])

# Statistical operations
print("\nMaximum mark:", marks.max())
print("Average mark:", marks.mean())