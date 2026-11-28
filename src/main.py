import json

path = input("Enter your veterans.json file path here: ")
style = None

frontRunner = {
    "Dodging Danger": 2012601,
    "Prudent Positioning": 2004501,
    "Ignited Spirit WIT": 2100501,
    "Groundwork": 2016001,
    "Racing Spirit: Stamina": 2101001
}

paceChaser = {
    "Groundwork": 2016001,
    "Uma Stan": 2015901,
    "Nimble Navigator": 2004901,
    "Racing Spirit: Stamina": 2101001,
    "Racing Spirit: Power": 2101101
}
lateSurger = {
    "Uma Stan": 2015901,
    "Nimble Navigator": 2004901,
    "Pedal to the Metal": 2024501,
    "Racing Spirit: Stamina": 2101001,
    "Racing Spirit: Power": 2101101
}
endCloser = {
    "Uma Stan": 2015901,
    "Nimble Navigator": 2004901,
    "Straightaway Spurt": 2006401,
    "Racing Spirit: Stamina": 2101001,
    "Racing Spirit: Power": 2101101
}

generics = {
    "Uma Stan": 2015901,
    "Nimble Navigator": 2004901,
    "Tail Held High": 2016101,
    "Slipstream": 2016501,
    "Ramp Up": 2004601,
    "Playtime's Over": 2016601,
    "Racing Spirit: Stamina": 2101001,
    "Racing Spirit: Power": 2101101
}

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
    print("6. Create your own")
    print("7. Exit")
    choice = input("Enter your choice (1-7): ")
    if choice == "1":
        style = frontRunner
        break
    elif choice == "2":
        style = paceChaser
        break
    elif choice == "3":
        style = lateSurger
        break
    elif choice == "4":
        style = endCloser
        break
    elif choice == "5":
        style = generics
        break
    elif choice == "6":
        print("Creating your own style is not implemented yet.")
    elif choice == "7":
        print("Exiting the program.")
        exit()
    else:
        print("Invalid choice. Please try again.")


    
