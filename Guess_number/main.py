import random


def guess(x):
  random_number = random.randint(1, x)
  count = 1

  while True:
    num = int(input(f"Enter your guess {count}: "))
    if num < random_number:
      print("Your guess is less than the number")
      count += 1
    elif num > random_number:
      print("Your guess is more than the number")
      count += 1
    else:
      print(f"Your guess is correct in {count} tries!")
      break


x = int(input("Enter the range of val: "))
guess(x)
