# Day 7 - If Else (even odd + age check)
# Think: if asks a yes/no question. True = first road.
# else means otherwise = second road. Only one road runs.
# == compares. = stores. 4 spaces = inside the road.
# num % 2 == 0 means even. age >= 18 means can vote.

number = int(input("Enter a number: "))
if number % 2 == 0:
    print("Even")
else:
    print("Odd")

age = int(input("Enter your age: "))
if age >= 18:
    print("You can vote")
elif age >= 13:
    print("Almost there - wait a few years")
else:
    print("Too young to vote")