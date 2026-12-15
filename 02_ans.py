import random
secret = random.randint(1, 50)
for i in range(1, 8):
    guess = int(input("Guess a number between 1 and 50: "))
    if guess > secret:
        print("Too high")
    elif guess < secret:
        print("Too low")
    else:
        print("Correct!")
        print("Number of guesses used =", i)
        break
else:
    print("You lost!")
    print("The secret number was", secret)
