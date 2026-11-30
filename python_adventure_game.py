# Building a Python Adventure Game with GitHub Copilot
# Author: Vikas Gupta

# Using Lists for locations and inventory
locations = ["Dark Forest", "Ancient Castle", "Hidden Cave"]
inventory = []

# Variables
player_health = 100
has_key = False

def show_intro():
    print("="*50)
    print("Welcome to the Python Adventure Game!")
    print("Your quest: Find the Treasure in the Hidden Cave")
    print("="*50)

def explore(location):
    global player_health, has_key
    print(f"\nYou are now in: {location}")
    
    if location == "Dark Forest":
        print("You found a mysterious key on the ground!")
        inventory.append("Magic Key")
        has_key = True
        print(f"Inventory: {inventory}")
    
    elif location == "Ancient Castle":
        print("A monster attacks you! You lose 20 health.")
        player_health -= 20
        print(f"Your health: {player_health}")
        
    elif location == "Hidden Cave":
        if has_key:
            print("🎉 Congratulations! You unlocked the treasure with Magic Key!")
            print("You completed the quest!")
            return True
        else:
            print("The treasure chest is locked. You need a Magic Key!")
            print("Go to Dark Forest first!")
    return False

# Main Game Loop
def play_game():
    show_intro()
    game_won = False
    
    while not game_won and player_health > 0:
        print("\nWhere do you want to go?")
        for i, loc in enumerate(locations, 1):
            print(f"{i}. {loc}")
        print("4. Quit Game")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == "1":
            game_won = explore(locations[0])
        elif choice == "2":
            game_won = explore(locations[1])
        elif choice == "3":
            game_won = explore(locations[2])
        elif choice == "4":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice! Try again.")
    
    if player_health <= 0:
        print("Game Over! Your health is 0.")

# Start Game
if __name__ == "__main__":
    play_game()
