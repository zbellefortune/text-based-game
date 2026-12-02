#text based game
# core game mechanics
    #be able to enter rooms, fight enemies, pick up items, use items, win when all enimies are dead
import random
import time
import re
import json
gameData = {"rooms":{"Entrance":{"number":1, }, "Hall":{"number":2, }, "Armoury":{"number":3, }, "Bedroom":{"number":4, }, "Kitchen":{"number":5, }, "Exit":{"number":6, }},
            "items":["Sword", "Potion", "Gold", "Shield", "Gun", "placeholder"], 
            "PlayerState":{"inventory":["Potion"], "PlayerHealth":100, "curRoom":"Entrance", "alive":"alive"},
            "stats":{"TotalDamageD":0, "TotalDamageL":0, "TotalHeald":0, "EnemiesKlld":0, "itemsLooted":0}
            }
# initialise each room to have a random item and choice of enemy
def setupGame(gameData):
    gameData["PlayerState"]["PlayerHealth"] = 100
    gameData["PlayerState"]["inventory"] = []
    gameData["PlayerState"]["curRoom"] = "Entrance"
    gameData["PlayerState"]["alive"] = "alive"
    for room in gameData["rooms"].values():
        room["enemy"] = random.choice([True, False])
        room["item"] = random.choice(gameData["items"])
        gameData["items"].remove(room["item"])

    for name, room in gameData["rooms"].items():
        print("room:", name, "item:", room["item"], "enemy:", room["enemy"])

# menu gives user a choice to pick an option of what they can do
def menu():
    while True:
        print("---Options---")
        print("1. Move")
        print("2. Check inventory")
        print("3. Search Room")
        print("4. Save/Load")
        print("5. Exit")
        choice = input("... ").strip()
        if choice in ["1","2","3","4","5"]:
            return choice
        else:
            print("pick an option 1 - 5")
            time.sleep(1)


def move(gameData):
    while True:
    # changes the players current room and is saved and returnd in game data
        print(f"You are in the {gameData["PlayerState"]["curRoom"]}")
        print("--Pick a room--")
        for room in gameData["rooms"]:
            if room == gameData["PlayerState"]["curRoom"]:
                print(end = "")
            else:
                print(f"{gameData['rooms'][room]['number']}. {room}")
        choice = input("...").strip()
        for name, room in gameData["rooms"].items():
            if str(room["number"]) == choice and name != gameData["PlayerState"]["curRoom"]:
                gameData["PlayerState"]["curRoom"] = name
                print(f"You moved to the {name}")
                return
        print("Invalid choice")
        time.sleep(1)
def checkInv(gameData):
    print("--Inventory--")
    x = 0
    for item in gameData["PlayerState"]["inventory"]:
        x += 1
        print(f"{x}. {item}")

def searchRoom(gameData):
    currentroom = gameData["PlayerState"]["curRoom"]
    item = gameData["rooms"][currentroom]["item"]
    if item == None:
        print("There is nothing here")
        time.sleep(1)
        return
    gameData["PlayerState"]["inventory"].append(item)
    gameData["rooms"][currentroom]["item"] = None
    print(f"You have found a {item}")
    time.sleep(1)


def save(gameData):
        while True:
            
            filename = input("Save as: ").strip()

            if re.fullmatch(r"[A-Za-z0-9._-]+", filename):
                if not filename.endswith(".json"):
                    filename += ".json"
                    break
            else:
                print("Invalid filename")
        with open(filename, "w") as file:
                json.dump(gameData, file)


                
def load(gameData):

    filename = input("Enter save file name: ").strip()

    if not filename.endswith(".json"):
        filename += ".json"

    print(f"Trying to open: {filename}")

    try:
        with open(filename, "r") as f:
            gameData = json.load(f)

        print("Game loaded successfully")

    except FileNotFoundError:
        print("That save file does not exist")
        time.sleep(3)

    except json.JSONDecodeError:
        print("Save file is corrupted")
        time.sleep(3)

    print("Load function finished")
    return gameData


def fight(gameData):
    PHealth = gameData["PlayerState"]["PlayerHealth"]
    EHealth = 100
    print("There is an enemy in this room...")
    while True:
        print(f"Player Health: {PHealth}")
        print(f"Enemy Health: {EHealth}")
        time.sleep(1)

        ## player Turn
        while True:
            choice = input("Attack or Heal? A/H").capitalize().strip()

            if choice == "A":

                damage = random.randint(20, 40)

                if "Sword" in gameData["PlayerState"]["inventory"]:

                    damage += random.randint(10, 20)

                EHealth -= damage
        
                if EHealth <= 0:
                    print("Enenmy Dead")
                    gameData["stats"]["EnemiesKlld"] += 1
                    time.sleep(1)
                    gameData["PlayerState"]["PlayerHealth"] = PHealth
                    return gameData
                gameData["stats"]["TotalDamageD"] += damage
                print(EHealth)
                print(f"you dealt {damage} damage!")
                time.sleep(1)
                break
            elif choice == "H" and "Potion" in gameData["PlayerState"]["inventory"]:
                heal = random.randint(20,40)
                gameData["stats"]["TotalHeald"] += heal
                print(f"you've healed {heal} health")
                time.sleep(1)
                break
            else:
                if choice == "H":
                    print("you dont have any potions")
                    time.sleep(1)
                else:
                    print("invalid option type A or H")
                    time.sleep(1)

        ## enemy turn
        choice = random.choice(["A", "H"])

        if choice == "A":
            print("Enemy attacking!!!")
            time.sleep(1)
            damage = random.randint(10,30)
            PHealth -= damage
            gameData["stats"]["TotalDamageL"] += damage
            print(f"Enemy did {damage} damage")
            time.sleep(1)
        else:
            print("Enemy is Healing")
            time.sleep(1)
            heal = random.randint(1,10)
            EHealth += heal
            print(f"Enemy healed {heal} health")
        # check if player is dead
        if PHealth <= 0:
            gameData["PlayerState"]["alive"] = "dead"
            return gameData

            #player dead
        
        
        
        

def main(gameData): # main code will run here
    setupGame(gameData)
    while True:
        choice = input("Would you like to begin? y/n").strip().upper()
        if choice == "Y":
            while True:

                choice = int(menu())

                if choice == 1:
                    move(gameData)
                    if gameData["rooms"][gameData["PlayerState"]["curRoom"]]["enemy"] == True:
                        fight(gameData)
                        if gameData["PlayerState"]["alive"] == "dead":
                            break
                elif choice == 2:
                    checkInv(gameData)
                elif choice == 3:
                    searchRoom(gameData)
                elif choice == 4:
                    while True:

                        choice = input("Save or load S/L").capitalize().strip()
                        if choice == "S":
                            save(gameData)
                            break
                        elif choice =="L":
                            gameData = load(gameData)
                            break
                        else:
                            print("invalid option")
                            time.sleep(1)
            
                elif choice == 5:
                    # exit
                    print("Goodbye!")
                    break
                
                else:
                    raise ValueError("somethings wrong")
        elif choice == "N":
            print("Goodbye!")
            break
        else:
            print("invalid choice pick y or n")

main(gameData)


#notes
    #make inventory give a description of what each item does