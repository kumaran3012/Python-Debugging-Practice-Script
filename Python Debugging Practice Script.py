import math

def calculate_average(numbers):
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)

def find_max(numbers):
    max_value = numbers[0]
    for n in numbers:
        if n > max_value:
            max_value = n
    return max_value

def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

data = [10, 5, 8, 20, 3]

avg = calculate_average(data)
maximum = find_max(data)

print("Average is:", avg)
print("Maximum is:", maximum)

print("Factorial of 5 is:", factorial(5))

for i in range(5):
    print("Square of", i, "is", i**2)

# Fixed math domain error by using positive number
result = math.sqrt(9)
print("Square root is:", result)
