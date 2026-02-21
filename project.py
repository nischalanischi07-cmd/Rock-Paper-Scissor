import random

def play_round(round_no):
    options = ["rock", "paper", "scissors"]
    print(f"\nRound {round_no} - Enter your choice (rock, paper, scissors):")
    user_choice = input().strip().lower()

    if user_choice not in options:
        print("Invalid choice. Please select rock, paper, or scissors.")
        return None

    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
        return "tie"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "rock") or \
         (user_choice == "scissors" and computer_choice == "paper"):
        print("You win this round!")
        return "user"
    else:
        print("Computer wins this round!")
        return "computer"


def play_game():
    print("Welcome to Rock, Paper, Scissors! Best of 3 (first to 2 wins)")

    user_wins = 0
    comp_wins = 0
    rounds_played = 0

    # Play up to 3 trials; first to 2 wins ends the match early
    while rounds_played < 3 and user_wins < 2 and comp_wins < 2:
        result = play_round(rounds_played + 1)
        if result is None:
            # invalid input - do not count this as a trial
            continue

        rounds_played += 1
        if result == "user":
            user_wins += 1
        elif result == "computer":
            comp_wins += 1

        print(f"Score -> You: {user_wins} | Computer: {comp_wins}")

        if user_wins == 2:
            print("\nYou won the round! Congratulations!")
            break
        if comp_wins == 2:
            print("\nComputer won the round. Better luck next time!")
            break

    else:
        # Reached 3 trials or loop ended without early break
        if user_wins > comp_wins:
            print("\nYou won the round by more wins!")
        elif comp_wins > user_wins:
            print("\nComputer won the round by more wins.")
        else:
            print("\nThe round is a draw!")


if __name__ == "__main__":
    play_game()