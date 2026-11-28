math = int(input("Enter marks in Math: "))
ice = int(input("Enter marks in ICE: "))
python = int(input("Enter marks in Python: "))

total = math + ice + python
average = total / 3

print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 75:
    print("Grade: B")
elif average >= 50:
    print("Grade: C")
else:
    print("Grade: Fail")
