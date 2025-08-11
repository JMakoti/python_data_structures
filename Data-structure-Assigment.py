# Week 2 Python Assigment: Data Structures

#Create an empty list
my_list = []
print("Initial empty list:", my_list)
#Output: Initial empty list: []

# Append items to the list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print("List after appending items:", my_list)
#Output: List after appending items: [10, 20, 30, 40]

#Insert value 15 at the second position in the list
my_list.insert(1, 15)
print("List after inserting 15 at second position:", my_list)
#Output: List after inserting 15 at second position: [10, 15, 20, 30, 40]

#Extend the list by adding another list [50, 60, 70]
newlist = [50, 60, 70]
my_list.extend(newlist)
print("List after extending with newlist:", my_list)
#Output: List after extending with newlist: [10, 15, 20, 30, 40, 50, 60, 70]

#Remove the last element from my_list
my_list.pop()
print("List after removing the last element:", my_list)
#Output: List after removing the last element: [10, 15, 20, 30, 40, 50, 60]

#Sort my_list in ascending order
my_list.sort()
print("List after sorting in ascending order:", my_list)
#Output: List after sorting in ascending order: [10, 15, 20, 30, 40, 50, 60]

#find the index of the value 30 in my_list
index_of_30 = my_list.index(30)
print("Index of value 30 in my_list:", index_of_30)
#Output: Index of value 30 in my_list: 3