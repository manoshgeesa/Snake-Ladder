import random

snakes = {99: 54, 70: 55}
ladders = {25: 45, 10: 29}

player = input("Enter your name: ")
pos = 0

print(f"Welcome {player}! Let's play Snakes and Ladders 🐍🪜")

while True:
    input("Press Enter to roll the dice...")
    
    dice = random.randint(1, 6)
    print(f"You rolled: {dice}")
    
    if pos + dice > 100:
        print("Can't move, need exact number to reach 100")
    else:
        pos += dice
        print(f"Moved to: {pos}")
        
        if pos in snakes:
            print("Oh no! Bitten by a snake 🐍")
            pos = snakes[pos]
            print(f"Slid down to: {pos}")
            
        elif pos in ladders:
            print("Great! Climbed a ladder 🪜")
            pos = ladders[pos]
            print(f"Climbed up to: {pos}")
    
    if pos == 100:
        print(f"🎉 Congratulations {player}, You Won!")
        break