import json
from pathlib import Path

path = input("Enter your veterans.json file path here: ")
skills = None

frontRunner = {
    "Dodging Danger": 201260,
    "Prudent Positioning": 200450,
    "Ignited Spirit WIT": 210050,
    "Groundwork": 201600,
    "Racing Spirit: Stamina": 210090
}

paceChaser = {
    "Groundwork": 201600,
    "Uma Stan": 201590,
    "Nimble Navigator": 200490,
    "Racing Spirit: Stamina": 210090,
    "Racing Spirit: Power": 210100
}

lateSurger = {
    "Uma Stan": 201590,
    "Nimble Navigator": 200490,
    "Pedal to the Metal": 202450,
    "Racing Spirit: Stamina": 210090,
    "Racing Spirit: Power": 210100
}

endCloser = {
    "Uma Stan": 201590,
    "Nimble Navigator": 200490,
    "Straightaway Spurt": 200640,
    "Racing Spirit: Stamina": 210090,
    "Racing Spirit: Power": 210100
}

generics = {
    "Uma Stan": 201590,
    "Nimble Navigator": 200490,
    "Tail Held High": 201610,
    "Slipstream": 201650,
    "Ramp Up": 200460,
    "Playtime's Over": 201660,
    "Racing Spirit: Stamina": 210090,
    "Racing Spirit: Power": 210100
}

def findSkillInstances(veteran, skills):
    instances = {}
    factors = [veteran["factor_info_array"]]
    for parent in veteran["succession_chara_array"]:
        if parent["position_id"] in [10, 20]:
            factors.append(parent["factor_info_array"])

    for skill, factorId in skills.items():
        starLevels = [0,0,0]
        for i, factor in enumerate(factors):
            for skill_info in factor:
                if skill_info["factor_id"] // 10 == factorId:
                    starLevels[i] = skill_info["factor_id"]%10
                    break
        instances[skill] = starLevels
    return instances

def calculateBasePercentages(skillInstances):
    baseRates = {0: 0.0, 1: 0.03, 2: 0.06, 3: 0.09}
    basePercentages = {}
    for skill, stars in skillInstances.items():
        percentages = [baseRates[star] for star in stars]
        basePercentages[skill] = percentages
    return basePercentages  


basePath = Path(__file__).parent

try:
    with open(path, "r") as file:
        veterans = json.load(file)
except:
    print("Error loading file. Please check the path and try again.")
    exit()
try:
    with open(basePath / "data" / "umas_global.json", "r", encoding="utf-8") as file:
        character_data = json.load(file)
    with open(basePath / "data" / "factors.json", "r", encoding="utf-8") as file:
        factor_data = json.load(file)
except:
    print("Error loading data directory.")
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
        skills = frontRunner
        break
    elif choice == "2":
        skills = paceChaser
        break
    elif choice == "3":
        skills = lateSurger
        break
    elif choice == "4":
        skills = endCloser
        break
    elif choice == "5":
        skills = generics
        break
    elif choice == "6":
        print("Creating your own style is not implemented yet.")
    elif choice == "7":
        print("Exiting the program.")
        exit()
    else:
        print("Invalid choice. Please try again.")

topveteran = {
    "UmaID": None,
    "UmaRating": 0,
    "CreateTime": None,
    "SkillInstances": None,
    "BasePercentages": None,
    "TotalInstances": 0
}
for veteran in veterans:
    skillInstances = findSkillInstances(veteran, skills)
    basePercentages = calculateBasePercentages(skillInstances)
    totalInstances = sum(sum(1 for star in levels if star != 0) for levels in skillInstances.values())
    if totalInstances > topveteran["TotalInstances"]:
        topveteran["UmaID"] = veteran["card_id"]
        topveteran["UmaRating"] = veteran["rank_score"]
        topveteran["CreateTime"] = veteran["create_time"]
        topveteran["SkillInstances"] = skillInstances
        topveteran["BasePercentages"] = basePercentages
        topveteran["TotalInstances"] = totalInstances

outfitId = topveteran["UmaID"]
umaId = outfitId // 100
print("\nTop Veteran:")
print("Uma Name: %s (%s)" % (character_data[str(umaId)]["name"][1], character_data[str(umaId)]["outfits"][str(outfitId)].strip("[]")))
print("Uma Rating:", topveteran["UmaRating"])
print("Create Time:", topveteran["CreateTime"]) 
print("Skill Instances:", topveteran["SkillInstances"])
print("Base Percentages:", topveteran["BasePercentages"])
print("Total Instances:", topveteran["TotalInstances"])