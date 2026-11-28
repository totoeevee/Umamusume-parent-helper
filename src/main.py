import json

path = input("Enter your veterans.json file path here: ")
try:
    with open(path, "r") as file:
        veterans = json.load(file)
except:
    print("Error loading file. Please check the path and try again.")
    exit()

print("Successfully loaded", len(veterans), "veterans!")