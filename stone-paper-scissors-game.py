from random import randint

def game_win(user, computer):
    if user == computer:
        return None
    elif user == 'st' and computer == 'pa':
        return False
    elif user == 'pa' and computer == 'st':
        return True
    elif user == 'sc' and computer == 'pa':
        return True
    elif user == 'pa' and computer == 'sc':
        return False
    elif user == 'st' and computer == 'sc':
        return True
    elif user == 'sc' and computer == 'st':
        return False


print("🎮 Welcome to the Rock Paper Scissors Game")
print("Type 'st' for stone, 'pa' for paper, 'sc' for scissors")
print("Type 'exit' or 'q' to quit the game\n")

while True:
    rand_no = randint(1, 3)

    user = input("Enter your choice: ").lower()

    if user in ['exit', 'q']:
        print("👋 Thanks for playing!")
        break

    if user not in ['st', 'pa', 'sc']:
        print("❌ Invalid choice! Try again.\n")
        continue

    print(f"You chose: {user}")

    if rand_no == 1:
        computer = 'st'
    elif rand_no == 2:
        computer = 'pa'
    else:
        computer = 'sc'

    print(f"Computer chose: {computer}")

    result = game_win(user, computer)

    if result is True:
        print("🎉 You win!!\n")
    elif result is None:
        print("🤝 It's a draw!\n")
    else:
        print("❌ You lose!\n")
