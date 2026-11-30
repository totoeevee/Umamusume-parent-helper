import json
from pathlib import Path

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
#Preset skills list, has the 5 most desirable skills for a style and their in game factor id. 
#Generics has 8 skills, being the 8 most generally applicable skill for most styles.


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
#Loops through each veteran and their 2 parents, looking for specific factors in the skills list, and returns an array of star counts

def calculateBasePercentages(skillInstances):
    baseRates = {0: 0.0, 1: 0.03, 2: 0.06, 3: 0.09}
    basePercentages = {}
    for skill, stars in skillInstances.items():
        percentages = [baseRates[star] for star in stars]
        basePercentages[skill] = percentages
    return basePercentages  
#Converts the starcount of each factor into the game's listed base percentage

def calculateAffinity(veteran):
    return [0, 0, 0] 
#Placeholder for future affinity calculations, for now the program only uses base probabilities(0 affinity)

def calculateInheritanceProbability(basePercentages, affinities):
    inheritanceRates = {}
    totalChances = 1.0
    for skill, chances in basePercentages.items():
        skillChance = 1.0
        for i, base in enumerate(chances):
            multiplier = 1.0
            if (i>0):
                multiplier = 0.5
            affinity = affinities[i]*multiplier
            missChance = 1.0 - (base * (1.0 + affinity/100.0))
            skillChance *= missChance
        runMissChance = skillChance**2
        totalChances *= 1-runMissChance
    return totalChances
#Uses basic statistics to find the chance of inheriting every skill with this one parent, useful for comparing parent strength

def calculatePassDownProbability(instances):
    totalPassDownChance = 1.0
    for skills, stars in instances.items():
        factorCount = sum(1 for star in stars if star > 0)
        passDownChance = 0.2 * 1.1**factorCount
        totalPassDownChance *= passDownChance
    return totalPassDownChance
#Uses the formula of 0.2 x 1.1^instances formula given by the game to calculate pass down probability

def findSkillsContainText(text):
    results = {}
    for id, name, type in factorData:
        if type == 3 and text.lower() in name.lower():
            results[id] = name
    return results


path = input("Enter your veterans.json file path here: ")
skills = None

basePath = Path(__file__).parent

try:
    with open(path, "r") as file:
        veterans = json.load(file)
except:
    print("Error loading file. Please check the path and try again.")
    exit()
try:
    with open(basePath / "data" / "TerumiCharacterData.json", "r", encoding="utf-8") as file:
        characterData = json.load(file)
    with open(basePath / "data" / "factors.json", "r", encoding="utf-8") as file:
        factorData = json.load(file)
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
        skills = chooseSkillsList()
        break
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
    "TotalInstances": 0,
    "HitAllChance": 0.0,
    "TotalPassDownChance": 0.0,
    "TotalChance": 0.0  
}
for veteran in veterans:
    skillInstances = findSkillInstances(veteran, skills)
    basePercentages = calculateBasePercentages(skillInstances)
    affinity = calculateAffinity(veteran)
    hitAllChance = calculateInheritanceProbability(basePercentages, affinity)
    totalInstances = sum(sum(1 for star in levels if star != 0) for levels in skillInstances.values())
    totalPassDownChance = calculatePassDownProbability(skillInstances)
    totalChance = hitAllChance * totalPassDownChance
    if totalChance > topveteran["TotalChance"]:
        topveteran["UmaID"] = veteran["card_id"]
        topveteran["UmaRating"] = veteran["rank_score"]
        topveteran["CreateTime"] = veteran["create_time"]
        topveteran["SkillInstances"] = skillInstances
        topveteran["BasePercentages"] = basePercentages
        topveteran["TotalInstances"] = totalInstances
        topveteran["HitAllChance"] = hitAllChance
        topveteran["TotalPassDownChance"] = totalPassDownChance
        topveteran["TotalChance"] = totalChance
outfitId = topveteran["UmaID"]
umaId = outfitId // 100 #Umas in the database have their uma id, and then a 2 digit number(usually 01 to 03) afterward to denote their outfit
for entry in characterData:
    if entry["charaId"] == umaId and entry["cardId"] == outfitId:
        uma_name = entry["charaName"]
        outfit_name = entry["cardTitle"].strip("[]")
        break

print("\nTop Veteran:")
print("Uma Name: %s (%s)" % (uma_name, outfit_name))
print("Uma Rating:", topveteran["UmaRating"])
print("Create Time:", topveteran["CreateTime"]) 
#print("Skill Instances:", topveteran["SkillInstances"])
#print("Base Percentages:", topveteran["BasePercentages"])
#print("Total Instances:", topveteran["TotalInstances"])
print("Chance to inherit every skill in a run: %.2f%%" % (topveteran["HitAllChance"] * 100))
print("Chance to pass down every desired skill: %.2f%%" % (topveteran["TotalPassDownChance"] * 100))
print("Probability of inheriting and passing down every desired skill: %.2f%%" % (topveteran["TotalChance"] * 100))