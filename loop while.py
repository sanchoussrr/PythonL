import random
i = 10

while i < 50:
    print(i)
    i += 10


while True:
    answer = input('Yes or no')
    if answer == 'no':
        print('Goodbye')
        break


random_num = random.randint(1, 5)
while True:
    num = int(input("Guess the number from 1 to 5:"))
    if num != random_num:
        print("try again...")
        continue
    print("congrats!", random_num, 'is the right answer')
    break

while True:
    try:
        first_num = float(input("Enter first number:"))
        second_num = float(input("Enter second number:"))
    except ValueError as e:
        print("Please enter a number")
        continue
    try:
        print("If we will divide fist and second number, it will be",
              first_num / second_num)
    except ZeroDivisionError as e:
        print("You cannot divide by zero")
        continue

    answer = input('Do you want to continue: (yes/no)?')
    if answer == "no":
        print('Goodbye')
        break
    elif answer == "yes":
        print('Lets continue')
        continue
