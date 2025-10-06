Marks = int(input('How many marks were you awarded'))
if Marks > 139:
    Grade = "S"
elif Marks > 120:
    Grade = "A+"
elif Marks > 91:
    Grade = "A"
elif Marks > 79:
    Grade = "B"
elif Marks > 66:
    Grade = "C"
elif Marks > 54:
    Grade = "D"
elif Marks > 42:
    Grade = "E"
elif Marks > 0:
    Grade = "U"
print ("You achieved A Grade:" and Grade)
