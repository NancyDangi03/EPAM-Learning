# 1. VARIABLES AND DATA TYPES

name = "Rahul"
age = 21
cgpa = 8.3
is_student = True

print("Name:", name)
print("Age:", age)
print("CGPA:", cgpa)
print("Student:", is_student)

print("Data type of name:", type(name))
print("Data type of age:", type(age))


# 2. TYPE CONVERSION

number = "100"
converted_number = int(number)

print("Original:", number, type(number))
print("Converted:", converted_number, type(converted_number))


# 3. OPERATORS

a = 15
b = 4

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)


# 4. CONDITIONAL STATEMENTS

marks = 85

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
else:
    print("Grade: Needs Improvement")


# 5. LOOPS

# For loop
print("\nFor Loop:")
for i in range(1, 6):
    print(i)

# While loop
print("\nWhile Loop:")
count = 1

while count <= 5:
    print(count)
    count += 1


# 6. STRINGS

message = "Python Programming"

print("\nOriginal String:", message)
print("Uppercase:", message.upper())
print("Lowercase:", message.lower())
print("Length:", len(message))
print("First Character:", message[0])
print("Substring:", message[0:6])
print("Replace:", message.replace("Python", "Java"))


# 7. LISTS

numbers = [10, 20, 30, 40, 50]

numbers.append(60)
numbers.remove(20)

print("\nList:", numbers)
print("First Element:", numbers[0])
print("List Length:", len(numbers))

# List traversal
for num in numbers:
    print(num)


# 8. TUPLES

coordinates = (10, 20)

print("\nTuple:", coordinates)
print("X Coordinate:", coordinates[0])


# 9. SETS

unique_numbers = {1, 2, 3, 3, 4, 4}

print("\nSet:", unique_numbers)

unique_numbers.add(5)
print("Updated Set:", unique_numbers)


# 10. DICTIONARIES

student = {
    "name": "Rahul",
    "age": 21,
    "branch": "CSE",
    "cgpa": 8.3
}

print("\nStudent Details:")
print(student["name"])
print(student["branch"])

student["year"] = 3

for key, value in student.items():
    print(key, ":", value)


# 11. FUNCTIONS

def calculate_sum(a, b):
    return a + b


def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"


print("\nFunction Examples:")
print("Sum:", calculate_sum(10, 20))
print("Number Type:", check_even_odd(7))


# 12. LIST COMPREHENSION

squares = [x ** 2 for x in range(1, 6)]

print("\nSquares:", squares)


# 13. EXCEPTION HANDLING

try:
    numerator = 10
    denominator = 0

    result = numerator / denominator
    print(result)

except ZeroDivisionError:
    print("\nError: Cannot divide by zero!")

finally:
    print("Exception handling completed.")


# 14. OBJECT-ORIENTED PROGRAMMING

class Student:

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def display_details(self):
        print("Student Name:", self.name)
        print("Marks:", self.marks)


student1 = Student("Rahul", 90)

print("\nOOP Example:")
student1.display_details()

