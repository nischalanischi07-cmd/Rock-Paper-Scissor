import random

def play_game():
    options = ["rock", "paper", "scissors"]
    
    print("Welcome to Rock, Paper, Scissors!")
    user_choice = input("Enter your choice (rock, paper, scissors): ").lower()
    
    if user_choice not in options:
        print("Invalid choice. Please select rock, paper, or scissors.")
        return
    
    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")
    
    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win!")
    else:
        print("You lose!")

# Run the game
play_game()