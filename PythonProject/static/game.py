from pyscript import document, when
import time
document.querySelector("#loaded").innerText = "Game ready!"

powerPoints=0
fizzClick=5
fizzPercent=0
fizzReward=1
item1bought=0
item2bought=0
fizzDownUpgraded=0
items={ #creates dictionary of the items, allowing it to be easily organised and easy to call on.
    "Strong wrists": {
        "name": "Strong wrists",
        "description":"Increases the rate of fizzing per click. Has a cost of:",
        "cost":round(3*(1.5**item1bought)), #formula for ramping prices on repeated purchases
        "effect":2, #the number the affected variable is changed by
        "affects":"fizzClick", #name of variable the upgrade affects
        "type":"item1bought" #used for the shop function to increase the variable stored here by 1
    },
    "Tightened seal": {
        "name": "Tightened seal",
        "description":"Slows the rate that the can de-fizzes. Has a cost of:",
        "cost":round(2*(1.2**item2bought)),
        "effect":-0.5,
        "affects":"fizzDownUpgraded",
        "type":"item2bought"
    }
}




def clicked(): #what happens when the can is clicked
    global fizzPercent #global just tells this subroutine i want to use the global version of the variable and not a local one
    global powerPoints
    global fizzReward
    global fizzClick
    fizzPercent+=fizzClick #increases the fizz amount by the fizzclick number
    if fizzPercent >= 100: #if fizz reaches max it gives powerpoints (multiplied by fizzreward multi)
        powerPoints += 1 * fizzReward
        fizzPercent=0 #resets fizz

def shopping(): #used for when shop is opened

    while True:
        try:
            for item in items:
                print(items[item]["name"]) #lists all items to user
            buying=input("What do you want to buy? Input 'cancel' to exit the shop.")
            if buying == "cancel": #lets user cancel a purchase
                break
            else:
                print(items[buying]["description"]) #prints description of what the user is buying
                print(items[buying]["cost"])
                confirm=input("Are you sure you want to buy this item?")
                if confirm == "yes":
                    if powerPoints >= items[buying]["cost"]: #checks if user can afford the item theyre buying
                        globals()[items[buying]["affects"]]+=items[buying]["effect"] #the globals function makes it so that the variable is affected and not the actual affects item in the dictionary
                        powerPoints-=items[buying]["cost"] #deducts cost from wallet
                        break
                    else:
                        print("broke ass")
                        break
                else:
                    print("ok")
                    break
        except KeyError:
            print("Invalid input.")

@when("click", "#can-btn")
def click_can(event):
    clicked()
    fizz = document.querySelector("#fizz-text")
    pp = document.querySelector("#powerpoints")
    fizz.innerText = "fizzPercent: ",fizzPercent
    pp.innerText = "powerPoints: ", powerPoints
