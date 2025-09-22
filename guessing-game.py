import random

# Generates a number between 1 and 100
secret_number = random.randint(1, 100)

guess = None  
previous_guess = None  
attempts = 0  

while guess != secret_number:
    guess = int(input("Guess a number between 1 and 100: "))
    attempts += 1

    # Check distance from secret number
    difference = abs(secret_number - guess)

    if difference == 0:
        print(f"🎉 Correct! You got it in {attempts} tries!")
        break
    elif difference <= 5:
        print("🔥 HOT! You’re very close!")
    elif difference <= 15:
        print("🌡️ Warm — getting there.")
    elif difference <= 30:
        print("❄️ Cold — still far away.")
    else:
        print("🥶 Freezing — way off!")

    # Compare with previous guess to say closer/farther
    if previous_guess is not None:
        if difference < abs(secret_number - previous_guess):
            print("👍 You’re getting closer!")
        elif difference > abs(secret_number - previous_guess):
            print("👎 You’re getting farther away!")

    # Standard hints
    if guess < secret_number:
        print("⬆️ Try a higher number.")
    elif guess > secret_number:
        print("⬇️ Try a lower number.")

    previous_guess = guess


