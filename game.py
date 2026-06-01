import random

player_name = input("Enter your name: ")  
score = 0                                
playing = True                            

print(f"\nWelcome {player_name} to the Number Guessing Game!")

while playing: 
    secret_number = random.randint(1, 10)
    attempts = 3

    print("\nGuess a number between 1 and 10.")

    while attempts > 0:
        guess = int(input("Enter your guess: "))

        if guess == secret_number:
            print("Correct! You win this round.")
            score += 10
            break
        elif guess < secret_number:
            print("Too low!")
        else:
            print("Too high!")

        attempts -= 1
        print("Attempts left:", attempts)

    if attempts == 0:
        print("You lost! The number was", secret_number)

    print("Current Score:", score)

    choice = input("Do you want to play again? (yes/no): ").lower()

    if choice != "yes":
        playing = False

print(f"\nGame Over! {player_name}, your final score is {score}.")