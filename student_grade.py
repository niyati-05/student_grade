import sys

if len(sys.argv) == 6:
    script_name = sys.argv[0]
    marks1 = int(sys.argv[1])
    marks2 = int(sys.argv[2])
    marks3 = int(sys.argv[3])
    marks4 = int(sys.argv[4])
    marks5 = int(sys.argv[5])

else:
    script_name = sys.argv[0]
    marks1 = "90"
    marks2 = "85"
    marks3 = "78"
    marks4 = "88"
    marks5 = "95"

total_marks = int(marks1) + int(marks2) + int(marks3) + int(marks4) + int(marks5)
average_marks = total_marks / 5
print(f"Total Marks: {total_marks}")
print(f"Average Marks: {average_marks:.2f}")
print("grade :")
if average_marks >= 90:
    print("A")
elif average_marks >= 80:
    print("B")
elif average_marks >= 70:
    print("C")
elif average_marks >= 60:
    print("D")
else:
    print("F")
