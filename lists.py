fruits = ["apple", "banana", "orange"]

fruits.append("pear")
print(fruits) # Prints ["apple", "banana", "orange", "pear"]

fruits.insert(1, "grape")
print(fruits) # Prints ["apple", "grape", "banana", "orange", "pear"]

fruits.remove("banana")
print(fruits) # Prints ["apple", "grape", "orange", "pear"]

removed_fruit =  fruits.pop(2)
print(fruits) # Prints ["apple", "grape", "pear"]
print(removed_fruit) # Prints "orange"

fruits.sort()
print(fruits) # Prints ["apple", "pear", "grape"]

fruits.reverse()
print(fruits) # Prints ["grape", "pear", "apple"]


person = {"name": "Juan", "age": 25, "city": "Madrid"}
print(person["name"]) # Prints "Juan"
print(person["age"]) # Prints 25
print(person["city"]) # Prints "Madrid"
print(person.keys()) # Prints dict_keys (["name", "age", "city"])
print(person.values()) # Prints dict_values (["Juan", 25, "Madrid"])
print(person.items()) # Prints dict_items ([("name", "Juan"), ("age", 25), ("city", "Madrid")])

person.update({"profession": "Engineer"})
print(person) # Prints {"name": "Juan", "age": 25, "city": "Madrid", "profession": "Engineer"}


# Sets: A set is a mutable and unordered data structure that allows us to store a collection of unique elements. Sets are enclosed in braces {} or crreated using the set() function.
# Sets support mathematical set operations, such as union (|), intersection (&), difference (-) and symmetric difference (^).

set1 = {1, 2, 3}
set2 = {3, 4, 5}

union = set1 | set2
print(union) # Prints {1, 2, 3, 4, 5}

intersection = set1 & set2
print(intersection) # Prints {3}

difference = set1 - set2
print(difference) # Prints {1, 2}

symmetric_difference = set1 ^ set2
print(symmetric_difference) # Prints {1, 2, 4, 5}

# add(element): adds an element to the set. 
# remove(element): removes an element from the set. If the element does not exist, it raises an error.
# discard(element): removes an element from the set if present. If the element does not exist, it does nothing.
# clear(): removes all elements from the set.

