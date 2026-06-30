d = {} # This is an empty dictionary

marks = {
    "Harry": 85,
    "Ron": 78
}

marks.update({"Harry":99, "Hermione": 92})
print(marks)


a = marks.get("Harry")
print(marks["Harry"]) # This will give an error if "Harry" is not in the dictionary
print(marks.get("Harry")) # This will return None if "Harry" is not in the dictionary

print(marks.pop("Ron")) # This will remove "Ron" from the dictionary and return his marks
print(marks)