import random

random_number = random.randint(1,100) # generates a random number between 1-100

print("Try and guess the number between 1-100, you have 5 attempts.") # tells the user the aim

attempts = 0 # sets attempts equal to zero

while True: # runs a loop to ensure the user inputs a number between 1-100
    try:
        guess = int(input("Guess a number between 1-100: ")) # asks for the user's input
        if guess > 0 and guess < 101:
            attempts = attempts + 1 # if the number is valid it adds an attempt on to the counter
            break
        else:
            print("Please select a number that is between 1-100.") # checks to see if it is between 1-100 and asks the user to input one if not
    
    except ValueError:
        print("Please enter a valid number: ") # checks to see if it is a number and tells the user to input one if not

while True: # runs a loop for the user to keep guessing numbers
    if guess > random_number:
        print("Your guess is too high! Guess something lower. ") # tells the user their guess is too high
    elif guess < random_number:
        print("Your guess is too low! Guess something higher. ") # tells the user their guess is too low
    else:
        print("You got it right! Congratulations!") # tells the user their guess is correct
        break
    print("You have used", attempts, "attempt(s)") # informs the user how many guesses they've had
    
    if attempts == 5:
        print("You Lose! You have run out of attempts.")
        print("The number you were trying to guess was : ", random_number) # checks to see if the user has had five guesses, if they have tells then they have lost and the correct number
        break
    
    while True: # a loop to make the user keep guessing and to check that the user is still inputting a number between 1-100
        try:
            guess = int(input("Guess again: "))

            if guess > 0 and guess < 101:
                attempts = attempts + 1
                break
            else:
                print("Please select a number between 1-100.")

        except ValueError:
            print("Please enter a valid number.")

    
        

