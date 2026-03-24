##List Scenario Question
marks = [78, 85, 90, 67, 85, 92]
##Add a new student's mark 88 to the list.
marks.append(88)
print(marks)

#Insert a late-submitted mark 80 at position 2.
marks.insert(2,80)
print(marks)

#Remove the first occurrence of mark 85.
marks.remove(85)
print(marks)

#Count how many students scored 85.
count_85 = marks.count(85)
print(count_85)

#Sort the marks in ascending order.
marks.sort()
print(marks)

#Reverse the list to show highest marks first.
marks.reverse()
highest_mark = max(marks)
print("Final List:", marks)
print("scored 85:", count_85)

##Tuple Scenario Question
categories = ("Electronics", "Clothing", "Home", "Books", "Clothing")
##Find the index of "Home" in the tuple.
index_home = categories.index("Home")
print("Index of Home:", index_home)


##Count how many times "Clothing" appears.
count_clothing = categories.count("Clothing")
print("Count of Clothing:", count_clothing)

##Convert the tuple into a list to add a new category "Toys".
categories_list = list(categories)
categories_list.append("Toys")

##Convert the list back into a tuple.
categories = tuple(categories_list)
print("Tuple:", categories)

# Initial dictionary
employees = {
    "Alice": 50000,
    "Bob": 60000,
    "Charlie": 55000
}


# Add a new employee "David"
employees["David"] = 52000

# Update "Alice" salary
employees["Alice"] = 52000

# Display all employee names
print("Employee Names:", employees.keys())

# Display all salaries
print("Salaries:", employees.values())

# Remove "Bob"
employees.pop("Bob")

# Get "Charlie" salary safely
charlie_salary = employees.get("Charlie")
print("Charlie's Salary:", charlie_salary)

# Final dictionary
print("Updated Employees:", employees)

# Initial sets
coding_club = {"Arun", "Meena", "Ravi", "Kiran"}
design_club = {"Meena", "Ravi", "Sita", "John"}

# Add "Priya" to the coding club
coding_club.add("Priya")
print("Coding Club:", coding_club)

# Students who are in both clubs
both_clubs = coding_club.intersection(design_club)
print("Students both clubs:", both_clubs)


# Students only in coding club
only_coding = coding_club.difference(design_club)
print("Only in Coding Club:", only_coding)

# Combine students from both clubs
combine_clubs = coding_club.union(design_club)
print("both clubs", combine_clubs)

# Remove "Kiran" safely
coding_club.discard("Kiran")
print(coding_club)


