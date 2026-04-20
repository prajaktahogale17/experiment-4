list=[17,58,05,15,19,12,13,20]
print(f"Original list: {list}")
max=list[0]
min=list[0] 
for i in list:
    if list[i]>list[max]:
        max=list[i]
    if list[i]<list[min]:
        min=list[i]
print(f"Maximum element in the list is: {max}")
print(f"Minimum element in the list is: {min}")
