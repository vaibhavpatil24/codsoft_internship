import random

# Choices
choices = ["rock", "paper", "scissors"]

# Scores
user_score = 0
computer_score = 0

def determine_winner(user_choice, computer_choice):
    if user_choice == computer_choice:
        return "tie"
    elif (user_choice == "rock" and computer_choice == "scissors") or \
         (user_choice == "scissors" and computer_choice == "paper") or \
         (user_choice == "paper" and computer_choice == "rock"):
        return "user"
    else:
        return "computer"

print("🎮 Welcome to Rock-Paper-Scissors Game!")
print("👉 Type 'rock', 'paper', or 'scissors' to play.")
print("🔚 Type 'exit' to quit the game.\n")

while True:
    # User Input
    user_input = input("Your choice (rock/paper/scissors): ").lower()

    if user_input == "exit":
        print("\n👋 Thanks for playing!")
        break
    elif user_input not in choices:
        print("❌ Invalid input. Please choose rock, paper, or scissors.\n")
        continue

    # Computer Choice
    computer_choice = random.choice(choices)
    print(f"🤖 Computer chose: {computer_choice}")

    # Determine Winner
    result = determine_winner(user_input, computer_choice)

    # Display Result
    if result == "tie":
        print("🤝 It's a tie!")
    elif result == "user":
        print("✅ You win!")
        user_score += 1
    else:
        print("❌ You lose!")
        computer_score += 1

    # Show Scores
    print(f"🏆 Score - You: {user_score} | Computer: {computer_score}\n")

    # Ask to play again
    play_again = input("Do you want to play another round? (yes/no): ").lower()
    if play_again not in ['yes', 'y']:
        print("\n🎯 Final Score:")
        print(f"🔹 You: {user_score}")
        print(f"🔹 Computer: {computer_score}")
        print("👋 Goodbye!")
        break
