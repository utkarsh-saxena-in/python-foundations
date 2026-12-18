import random

secret_number = random.randint(1,100)
attempts = 0

print("\nWelcome To Number Guessing Game Designed By Utkarsh Saxena")
print("\nBe Ready To Guess The Number!!")

while True:
    guess = int(input("\nEnter Your Guess: "))
    attempts +=1


    if guess>secret_number:
        print("\nToo High ! Guess A Lower Number")

    elif guess<secret_number:
        print("\nToo Low ! Guess A Higher Number")
    else:
        print(f"\nCongratulations ! You Guessed The Right Number In {attempts} Attempts")
        break