# 📚 DICTIONARY BASICS - BUILD UP SLOWLY

# ============================================================================
# LEVEL 1: Creating and accessing
# ============================================================================

# TODO 1: Create a dict with 3 people and their ages
# Example: {"Alice": 25, "Bob": 30, "Charlie": 35}

people = {"Bob": 34, "YOMOMMA": 32, "TOILET": 54, "Alice": 25}

family = {"iloveyou": 4, "eh":6, "youre the worst":9}

numbers = {4:4,6:5435, 6435.6435:54243.423}

print("Level 1 - Your dict:", people, "FAMILY: ", family)

print("SOME NUMBERS: ", numbers)
print()


# ============================================================================
# LEVEL 2: Adding new items
# ============================================================================

# TODO 2: Add a new person "Diana" with age 28 to the people dict

print("Level 2 - After adding Diana:")

people["Diana"] = 28

people["key"] = "value"

numbers[342] =534.542332484324324

print(people, numbers)

crazy = {'dicts' : 'wild'
}

crazy["wack"] = "how can you add stuff outta thin air"


print(crazy)


# ============================================================================
# LEVEL 3: Getting values safely
# ============================================================================

# TODO 3: Get Bob's age using .get()
# bob_age = None  # Replace this with .get()



bob_age = people.get("Bob", 0)

# TODO 4: Try to get "Zara" (who doesn't exist) using .get() with default 0
# zara_age = None  # Replace this

zara_age = people.get("Zara", 0)

print("Level 3 - Bob's age:", bob_age)
print("Level 3 - Zara's age:", zara_age)
print()


# ============================================================================
# LEVEL 4: Checking if key exists
# ============================================================================

# TODO 5: Check if "Alice" is in the dict, print "Found" or "Not found"


if people.get("Alice"): 
    print("found")

else: 
    print("Not found")
print()


# Problem: count letters in a short string

# Task:
# given a string like "abbca"
# create a dictionary to count how many times each letter appears
# don’t worry about loops yet — just do one letter at a time


string = "abbca"
counting_string_values = {}


for i in string: 
    count_output = counting_string_values.get(i, 0)
    print(count_output)
    if count_output == 0: 
        counting_string_values[i] = 0
    
    counting_string_values[i] = counting_string_values[i] + 1


print(counting_string_values)


# ============================================================================
# LEVEL 5: Simple counting with a loop
# ============================================================================

# TODO 6: Count how many times each number appears
# Given: [1, 2, 1, 3, 2, 1]
# Should create: {1: 3, 2: 2, 3: 1}

numbers = [1, 2, 1, 3, 2, 1]
counts = {}

for i in numbers: 
    
    does_exist = counts.get(i, 0)
    
    if does_exist == 0: 
    
        counts[i] = 0 ## Creation of the key-value pair 
    
    
    counts[i] = counts[i] + 1
    
    
    
    

# Loop through numbers
# For each number, use .get() to get current count (or 0)
# Add 1 to it
# Store back in counts

print("Level 5 - Number counts:", counts)
print()


# ============================================================================
# LEVEL 6: Looping through a dict
# ============================================================================

# TODO 7: Loop through people dict and print each person and their age
# Format: "Alice is 25 years old"

print("Level 6 - All people:")

for i in people: 
    print(f"{i} is {people[i]} years old")

print()


# ============================================================================
# LEVEL 7: Building a dict from scratch
# ============================================================================

# TODO 8: Given a list of words, count how many times each word appears
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]

# Create empty dict
word_counts = {}

for i in words: 
    in_or_out = word_counts.get(i, 0)
    
    if in_or_out == 0: 
        word_counts[i] = 0
    
    word_counts[i] = word_counts[i] + 1



print("Level 7 - Word counts:", word_counts)
print()


# ============================================================================
# LEVEL 8: Update existing value
# ============================================================================

# TODO 9: Alice had a birthday! Increase her age by 1

#Increasing Alice's age. 

#I have to figure out how to update. 

print("Alice's old age ", people.get("Alice"))

people["Alice"] = people["Alice"] + 1

print("Level 8 - Alice's new age:", people.get("Alice"))
print()




# ============================================================================
# LEVEL 9: Simple filtering
# ============================================================================

# TODO 10: Create a new dict with only people over 30
over_30 = {}

for i in people: 
    if people[i] > 30:
        over_30[i] = people[i]
        

# Loop through people.items()
# If age > 30, add to over_30 dict

print("Level 9 - People over 30:", over_30)