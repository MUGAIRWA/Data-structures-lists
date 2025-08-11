# creating empty list
my_list = []

# appending elements to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

# printing the list
print("List after appending elements:", my_list)

# inserting an element at a specific position
my_list.insert(1, 15) # inserting 15 at second position 

# printing the list after insertion
print("List after inserting 15 at second position:", my_list)

# extending the list with another list
another_list = [50, 60, 70]
my_list.extend(another_list)

# printing the list after extending
print("List after extending with another list:", my_list)

# remove the last element from the list
my_list.pop()

# printing the list after popping
print("List after popping the last element:", my_list)

# sorting the list in ascending order
my_list.sort()

# printing the sorted list
print("List after sorting:", my_list)