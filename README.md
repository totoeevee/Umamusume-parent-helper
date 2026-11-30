# Umamusume-parent-helper
Application to help find the optimal parents for obtaining certain skills while parenting in the game Umamusume, given a .json of the player's current veterans.

## The problem: 
Umamusume is a very complicated game, and the parenting aspect of the game is even more so. Any given player's list of veterans can be quite large, so finding the optimal parent for a certain set of skills can be difficult to find efficiently. The aim of this project is to help streamline this process by helping find the most optimal parent for a preset list of skills(and allowing for user choice in the future). 

## How it works: 
By using Python's native json library, the program will read the player's veterans.json, given by either the Hachimi plugin or any other Veteran extractor program. Then, the program will scan each veteran for the aspects that matter in the parent making process: the number of instances of each skill, and the star level of each factor. By calculating the base percentage of passing down a skill using the number of instances, as well as calculating the base percentage of inheriting the skill with star levels, the program will be able to find the base chance of obtaining every desired skill and passing it down. This way, the program will be able to determine the veteran with the highest percentage of creating a successful parent and output the name, outfit name, creation date, and the relevant chances of the best veteran. 

## Tech stack: 
This program will only use Python's base libraries, as data sourcing comes from an external plugin to the game. 

## Installation: 
### Step 1: install Python
Go to https://python.org to install Python if you haven't
To verify your installation, go to a terminal and run the following command: \
```python --version```

### Step 2: Clone the repo
Continue using the terminal and run the following command: \
```git clone https://github.com/totoeevee/Umamusume-parent-helper``` \
Alternatively, you can download the repo as a .zip file and extract it.

### Step 3: Run the program
In terminal, cd to the directory of the clone and run the following command: \
```python main.py``` \
No extra installation is required, as this project only uses default python libraries.

#### Extra note: 
This program does rely on a user-provided json file that comes from many plugins and apps, such as hachimi or umadump. 
## Roadmap: 
- [x] Make sure the program correctly reads the json file 
- [x] Implement preset skill lists 
- [x] Ensure number of instances for each skill is accurate to each veteran 
- [x] Calculate the base chances of inheriting a skill based on star count of each factor 
- [x] Correctly find the best veteran given the base inherit chances and pass down probability 
- [x] Allow for user selected skill lists, in addition to the preset skill lists

## Demo: 
https://youtu.be/EODVfgLve0c 

