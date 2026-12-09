game_name = "Secret Guess Game"
print(f"Let's play Obi's {game_name}! Are you ready to take a guess?")

secret_number = 16

for attempt in range(1, 6):
    guess = int(input(f"Attempt {attempt} of 5. Guess a number from 1 to 20: "))

    if guess == secret_number:
        print(f"Correct! 🎉 You got it in {attempt} attempt(s).")
        break
    elif guess >= secret_number - 3 and guess <= secret_number + 3:
        if guess > secret_number:
            print("You're getting close! 🔥 But a bit too high.")
        else:
            print("You're getting close! 🔥 But a bit too low.")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Too low!")
else:
    print(f"Game over! The number was {secret_number}.")
