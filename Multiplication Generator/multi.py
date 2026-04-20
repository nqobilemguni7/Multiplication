# Ask user for a number
num = int(input("Enter a number: "))

print(f"\nMultiplication Table for {num}:")

# Loop from 1 to 20
for i in range(1, 20):
    print(f"{num} x {i} = {num * i}")
    
    