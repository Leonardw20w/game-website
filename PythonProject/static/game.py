import time
import threading

powerPoints = 0
fizzClick = 5
fizzPercent = 0
fizzReward = 1
item1bought = 0
item2bought = 0
fizzDownUpgraded = 0
fizzDifficulty = 0
items = {  # creates dictionary of the items, allowing it to be easily organised and easy to call on.
    "Strong wrists": {
        "name": "Strong wrists",
        "description": "Increases the rate of fizzing per click. Has a cost of:",
        "cost": 3,  #base costs
        "effect": 2,  # the number the affected variable is changed by
        "affects": "fizzClick",  # name of variable the upgrade affects
        "purchased": "item1bought",  # used for the shop function to increase the variable stored here by 1
        "costMultiplier":1.5, #used for multiplying the costs with the ramping amounts
    },
    "Tightened seal": {
        "name": "Tightened seal",
        "description": "Slows the rate that the can defizzes. Has a cost of:",
        "cost": 2,
        "effect": -0.5,
        "affects": "fizzDownUpgraded",
        "purchased": "item2bought",
        "costMultiplier":1.2,
    }
}


def clicked():  # what happens when the can is clicked
    global fizzPercent  # global just tells this subroutine i want to use the global version of the variable and not a local one
    global powerPoints
    global fizzReward
    global fizzClick
    global fizzDifficulty
    fizzPercent += fizzClick  # increases the fizz amount by the fizzclick number
    if fizzPercent >= 80+20*fizzDifficulty:  # if fizz reaches max it gives powerpoints (multiplied by fizzreward multi)
        powerPoints += 1 * fizzReward
        fizzPercent = 0  # resets fizz


def shopping():  # used for when shop is opened
    global powerPoints
    while True:
        try:
            for item in items:
                print(items[item]["name"])  # lists all items to user
            buying = input("What do you want to buy? Input 'cancel' to exit the shop.")
            if buying == "cancel":  # lets user cancel a purchase
                break
            else:
                print(items[buying]["description"])  # prints description of what the user is buying
                print(items[buying]["cost"])
                while True:
                    amount=int(input("How many would you like to buy?"))
                    try:
                        if amount>= 1:
                            break
                        else:
                            print("Must be a number greater or equal to than one.")
                    except:
                        print("Please input a valid number greater than or equal to one.")

                counter = globals()[items[buying]["purchased"]]

                totalCost=0

                for i in range(amount):
                    totalCost+=round(items[buying]["cost"] *
                                     (items[buying]["costMultiplier"] ** (counter+i)))
                print("This will cost you", totalCost, "Power Points.")
                confirm = input("Are you sure you want to buy this?")
                if confirm == "yes":
                    if powerPoints >= totalCost:  # checks if user can afford the item they're buying
                        globals()[items[buying]["affects"]] += items[buying]["effect"]*amount  # the globals function makes it so that the variable is affected and not the actual affects item in the dictionary
                        globals()[items[buying]["purchased"]] += amount #tracks how many of said item has been bought
                        powerPoints-=totalCost  # deducts cost from wallet
                        break
                    else:
                        print("broke ass")
                        break
                else:
                    print("ok")
                    break
        except KeyError:
            print("Invalid input.")


def difficulty():
    global fizzDifficulty
    print(
        "Choose a difficulty level. The higher the number you input, the greater the reward, but the higher the amount of clicking and the rate of defizzing.")
    fizzDifficulty = int(input("Default difficulty is one."))



def defizz():
    global fizzPercent
    global fizzDifficulty
    global fizzDownUpgraded
    while True:
        if fizzPercent > 0:
            fizzPercent -= fizzDifficulty*1.8 - fizzDownUpgraded
        if fizzPercent < 0:
            fizzPercent=0

        time.sleep(0.2)


threading.Thread(target=defizz, daemon=True).start()
