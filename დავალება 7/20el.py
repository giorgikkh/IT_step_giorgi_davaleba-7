import random

numbers = [random.randint(-50, 50) for _ in range(20)]

even_numbers = [n for n in numbers if n % 2 == 0]

print("პირველი სია:", numbers)
print("ლუწი რიცხვების სია:", even_numbers)