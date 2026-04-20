# Program to demonstrate list slicing

# Sample list
numbers = [10, 20, 30, 40, 50, 60, 70, 80]

print("Original list:", numbers)

# Slice from index 2 to 5 (exclusive)
print("Slice [2:5]:", numbers[2:5])

# Slice from beginning to index 4 (exclusive)
print("Slice [:4]:", numbers[:4])

# Slice from index 3 to end
print("Slice [3:]:", numbers[3:])

# Slice with step (every 2nd element)
print("Slice [::2]:", numbers[::2])

# Slice with negative indices
print("Slice [-4:-1]:", numbers[-4:-1])

# Reverse the list using slicing
print("Reversed list:", numbers[::-1])
