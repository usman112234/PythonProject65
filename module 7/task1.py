import random

def roll():
    return random.randint(1,6)

while True:
    dice = roll()
    print(dice)
    if dice == 6:
        break