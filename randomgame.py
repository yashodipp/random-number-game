import random

def play_game():
    number = random.randint(1, 100)
    attempt = 0

    while True:
        guess = int(input("Enter your number: "))
        attempt += 1

        if guess < number:
            print("Too low")
        elif guess > number:
            print("Too high")
        else:
            print("🎉 Golu won!")
            print("Attempts:", attempt)
            break

play_game()
