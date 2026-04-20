my_list = [10, 4, 7, 34, 43, 23, 56, 7, 12, 4, 56, 78, 34, 23, 45, 56, 67, 78]

print(f"Original list: {my_list}")

# Remove duplicates while preserving order
unique_list = []
for item in my_list:
    if item not in unique_list:
        unique_list.append(item)

print(f"List after removing duplicates: {unique_list}")

# Alternative using set (order not preserved)
# unique_list = list(set(my_list))
# print(f"List after removing duplicates: {unique_list}")