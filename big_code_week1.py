
print("====================================")
print(" GOOGLE - THE BIG CODE")
print(" WEEK 1 BASELINE ASSESSMENT")
print("====================================")

# 1. Addition of Two Numbers

print("\n1. ADDITION")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Sum =", a + b)


# 2. Even or Odd

print("\n2. EVEN OR ODD")

n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. Largest of Three Numbers

print("\n3. LARGEST NUMBER")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest =", a)
elif b >= a and b >= c:
    print("Largest =", b)
else:
    print("Largest =", c)


# 4. Positive, Negative or Zero

print("\n4. NUMBER CHECK")

n = int(input("Enter a number: "))

if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")


# 5. Grade Calculation

print("\n5. GRADE CALCULATION")

mark = int(input("Enter your mark: "))

if mark >= 90:
    print("Grade A")
elif mark >= 80:
    print("Grade B")
elif mark >= 70:
    print("Grade C")
elif mark >= 50:
    print("Grade D")
else:
    print("Fail")


# 6. Multiplication Table

print("\n6. MULTIPLICATION TABLE")

n = int(input("Enter a number: "))

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# 7. Sum of Numbers

print("\n7. SUM OF NUMBERS")

total = 0

for i in range(1, 11):
    total = total + i

print("Total =", total)


# 8. Factorial

print("\n8. FACTORIAL")

n = int(input("Enter a number: "))

if n < 0:
    print("Invalid Number")
else:
    fact = 1

    for i in range(1, n + 1):
        fact = fact * i

    print("Factorial =", fact)


print("\n====================================")
print(" WEEK 1 ASSESSMENT COMPLETED")
print("====================================")
