# CSA0822 | Python Programming | Slot D | Session 9
# Basic input, output and arithmetic
# Run the whole file with Python 3 or run each numbered section separately.

# 1. Area of a circle
import math

radius = float(input("Radius in cm = "))
area = math.pi * radius ** 2
print(f"Circle area = {area:.2f} square cm")

# 2. Area of a rectangle
length = float(input("Length in cm = "))
width = float(input("Width in cm = "))
print(f"Rectangle area = {length * width:.2f} square cm")

# 3. Simple interest
principal = float(input("Principal in rupees = "))
rate = float(input("Annual interest rate in percent = "))
years = float(input("Time in years = "))
interest = principal * rate * years / 100
print(f"Simple interest = Rs {interest:.2f}")

# 4. Convert Celsius to Fahrenheit
celsius = float(input("Temperature in Celsius = "))
fahrenheit = celsius * 9 / 5 + 32
print(f"Temperature = {fahrenheit:.1f} F")

# 5. Predict the total and average of three numbers, then check them.
# Set A prediction: 10 + 20 + 30 = 60. The average is 60 / 3 = 20.
# Set B prediction: 12 + 18 + 25 = 55. The average is 55 / 3 = 18.33
# when rounded to two decimal places.
a, b, c = map(float, input("Three numbers = ").split())
total = a + b + c
average = total / 3
print(f"Total = {total:.2f}")
print(f"Average = {average:.2f}")

# Sample input and output, set A
# Radius in cm = 5
# Circle area = 78.54 square cm
# Length in cm = 8
# Width in cm = 4
# Rectangle area = 32.00 square cm
# Principal in rupees = 5000
# Annual interest rate in percent = 6
# Time in years = 2
# Simple interest = Rs 600.00
# Temperature in Celsius = 37
# Temperature = 98.6 F
# Three numbers = 10 20 30
# Total = 60.00
# Average = 20.00

# Sample input and output, set B
# Radius in cm = 2.5
# Circle area = 19.63 square cm
# Length in cm = 7.5
# Width in cm = 3
# Rectangle area = 22.50 square cm
# Principal in rupees = 7500
# Annual interest rate in percent = 4.5
# Time in years = 3
# Simple interest = Rs 1012.50
# Temperature in Celsius = -40
# Temperature = -40.0 F
# Three numbers = 12 18 25
# Total = 55.00
# Average = 18.33
