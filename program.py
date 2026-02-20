print("✈️ Welcome to Battle Drop Game!")
print("You are jumping from the plane...")

place = input("Where do you want to land? (snow mountain / forest): ").lower()

if place == "snow mountain":

    print("\nYou landed in the snow mountain!")
    print("\nYou are shivering in the cold...")

    choice1 = input("Would you like to search for the weapons first or the jacket?(weapons/jacket):").lower()

    if choice1 == "weapons":
        print("You have died from shivering in the cold!!")
    if choice1 == "jacket":
        print("You have survived the cold!!")

    print("You have found a loot box!!")

    choice2 = input("Would you like to take the grenade or sniper?(grenade/sniper)").lower()

    if choice2 == "grenade":
        print("You got a grenade!!")
    if choice2 == "sniper":
        print("You got a sniper!!")

    print("You spotted an enemy!!")

    choice3 = input("Would you like to run or fight the enemy?(run/fight)").lower()

    if choice3 == "run":
        print("You got caught!! \nGAME OVER")
    if choice3 == "fight":
        print("You won the fight!! \nCongratulations!! You have crossed this level")

elif place == "forest":

        print("\nYou landed in the forrest!")
        print("\nYou spotted a lion...")

        choice1 = input("Would you like to run or fight the lion?(run/fight)").lower()

        if choice1 == "run":
            print("You got caught!! \n GAME OVER")
        if choice1 == "fight":
            print("You have survived with little injuries!!")
   
        print("You have found a medical box!!")

        choice2 = input("Would you like to take medical box?(yes/no)").lower()

        if choice2 == "yes":
            print("You have healed!!")
        if choice2 == "no":
            print("You have died from the injury!!")

        print("You spotted an animal again while searching for food...")

        choice3 = input("Would you like to take the food or weapons to fight?(food/weapons)").lower()

        if choice3 == "food":
            print("You got caught!! \n GAME OVER")
        if choice3 == "weapons":
            print("You got the weapon and won the fight !! \nCongratulations!! You have crossed this level")
   
else:
    print("Invalid choice!!")
