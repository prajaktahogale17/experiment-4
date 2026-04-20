my_list = [10, 20, 30, 40, 50, 60]

element = int(input("Enter the element to search: "))

if element in my_list:
    index = my_list.index(element)
    print(f"Element {element} found at index {index}.")
else:
    print(f"Element {element} not found in the list.")