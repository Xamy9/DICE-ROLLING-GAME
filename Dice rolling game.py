
import random  # import the random module:
import time    # import the time module:


print("WELCOME TO DICE ROLLIMG GAME🎮🎲🎡")


print("DICE SIDES")
Dice_sides = ["side.1", "side.2", "side.3", "side.4", "side.5", "side.6" ]
for sides in Dice_sides:
    print(sides)




while True:
    Roll_dice = input("Do you want to roll a dice? 🕹👉('YES' or 'NO'): ").upper()
    if Roll_dice == 'YES':
        pass

    elif Roll_dice == 'NO':
        print("Game over.Thank you for playing!")
        break
    
    else:
        print("INVALID SYNTAX")
        break
        
    user_choice = int(input("Choose any number from (1,6): "))
    Rolling  = random.randint(1,6)
      
    print("ROLLING DICE >>>>>>>>>>...........")
    for t in range(5, 0, -1):
        print(f"{t}👊🎲🎲...")
        time.sleep(1)
        
      

    if user_choice == Rolling:
        print("You won!!😀🏆")
        print(f"You rolled {Rolling}")
        
    else:
        print("You lose😭😡")
        print(f"You rolled {Rolling}")
        
        
        
    
    
      
    