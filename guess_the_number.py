#Write a 'guess the number' game using a while loop and the random module that tells the player 'too high' or 'too low' and counts the tries.
import random
number = random.randint(1, 100)
count = 0
print("Welcome to Guess the Number Game!")
print("Guess a number between 1 and 100")
while True:
  guess = int(input("Enter your guess:"))
  count +=1
  if guess > number:
    print("Too high! Try again.")
  elif guess < number:
          print("Too low! Try again.")
  else:
    print("Congratulations! You guessed the correct number.")
    print("Number of attempts:",count)
    break