import random 
print("guessing the secret number between 1 and 10")
secret_number=random.randint(1,10)
while True:
    guess=int(input("enter a number: "))
    if guess==secret_number:
      print("you guessed it right")
      break
    elif guess<secret_number:
       print("your guess is too low,try again")
    else:
       print("your guess is too high,try again")
       