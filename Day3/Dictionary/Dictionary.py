# Initialize a dictionary
student = {
    "name": "Alex",
    "age": 20,
    "course": "Python"
}
print("\nInitial dictionary:", student)

# Read values
print("\nName:", student["name"])

# Add and update values
student["grade"] = "A"       # add a new key
student["age"] = 21          # update an existing key
student.update({"city": "Boston", "active": True})
print("\nAfter adding/updating:", student)

# Check whether a key exists
print("\nHas course?", "course" in student)

# Dictionary size and views
print("\nNumber of entries:", len(student))
print("\nKeys:", list(student.keys()))
print("\nValues:", list(student.values()))
print("\nKey-value pairs:", list(student.items()))

# Loop through a dictionary
print("\nEntries:")
for key, value in student.items():
    print(key, "=", value)

# Remove entries
removed_grade = student.pop("grade")
print("\nRemoved grade:", removed_grade)
del student["active"]
print("\nAfter deletions:", student)

# Copy a dictionary
student_copy = student.copy()
print("\nCopy:", student_copy)

# Remove all entries (shown on the copy to keep the original)
student_copy.clear()
print("\nCleared copy:", student_copy)