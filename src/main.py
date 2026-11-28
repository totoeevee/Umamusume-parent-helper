import json

path = input("Enter your veterans.json file path here: ")
style = None
try:
    with open(path, "r") as file:
        veterans = json.load(file)
except:
    print("Error loading file. Please check the path and try again.")
    exit()

print("Successfully loaded", len(veterans), "veterans!\n")

while True:
    print("Choose a preferred running style:")
    print("1. Front Runner")
    print("2. Pace Chaser")
    print("3. Late Surger")
    print("4. End Closer")
    print("5. Generics")
    print("6. Exit")
    choice = input("Enter your choice (1-5): ")
    if choice == "1":
        style = 1
        break
    elif choice == "2":
        style = 2
        break
    elif choice == "3":
        style = 3
        break
    elif choice == "4":
        style = 4
        break
    elif choice == "5":
        style = 5
        break
    elif choice == "6":
        print("Exiting the program.")
        exit()
    else:
        print("Invalid choice. Please try again.")


    
