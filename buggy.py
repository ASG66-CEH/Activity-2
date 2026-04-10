# Buggy Python Code Example

def calculate_average(numbers):
    total = 0
    for i in range(len(numbers)):
        total = total + numbers[i]
    
    average = total / len(numbers)
    return average

nums = [10, 20, 30, 40, 50]

# Intentional bug: passing wrong variable name
result = calculate_average(num)

print("Average is: " + result)
