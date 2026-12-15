# Day 8 - Marks to grade (elif)
# Think: Python checks questions from the top.
# First True road wins, then Python stops.
# Order matters: 90 first, then 80, then 60.
# >= means this number or more. 90=A, 80=B, 60=C.

marks = int(input("Enter your marks: "))
if marks >= 90:
    print("Grade A")
elif marks >= 80:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")