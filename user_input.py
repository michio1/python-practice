# Day 5 - Input
# Think: input() asks a question and waits.
# input() always gives words (str).
# int(input(...)) asks, then turns words into a number.

name = input("What is your name? ")
print("Hello," ,name)
age = int(input("How old are you? "))
next_year = age + 1
print("Next year you will be " + str(next_year))