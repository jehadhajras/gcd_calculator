def gcd(a, b):
    # Continue looping until b becomes zero
    while b:
        # Swap a with b, and b with the remainder of a divided by b
        a, b = b, a % b  
    return a  # When the loop ends, a contains the GCD

# Get user input
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))

# Print the result
print(f"The GCD of {num1} and {num2} is {gcd(num1, num2)}")

